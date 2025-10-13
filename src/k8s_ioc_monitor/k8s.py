#!/usr/bin/env python

"""
Prints a list of cluster IPs or DNS names of IOCs running in the current namespace.
"""

from dataclasses import dataclass

from kubernetes import client, config

from k8s_ioc_monitor.exceptions import UiError


@dataclass
class Ioc:
    name: str
    enabled: bool
    restarts: int


class K8sIocs:
    """
    A class to manage a connection to the k8s API and do basic monitoring and
    management of EPICS IOCs
    """

    def __init__(self, namespace: str | None = None):
        # configure K8S and make some API clients
        try:
            config.load_incluster_config()
            self.in_cluster = True
        except config.ConfigException:
            config.load_kube_config()
            self.in_cluster = False
        self.apps_api = client.AppsV1Api()
        self.core_api = client.CoreV1Api()

        if self.in_cluster:
            ns_path = "/var/run/secrets/kubernetes.io/serviceaccount/namespace"
            with open(ns_path) as f:
                self.namespace = f.read().strip()
        else:
            assert namespace is not None, "namespace not supplied"
            self.namespace = namespace

    def _is_ioc(self, resource) -> bool:
        return resource.metadata.labels is not None and (
            "is_ioc" in resource.metadata.labels or "ioc" in resource.metadata.labels
        )

    def _get_sts(self, name: str) -> client.V1StatefulSet:
        try:
            sts = self.apps_api.read_namespaced_stateful_set(
                name=name, namespace=self.namespace
            )
        except Exception as e:
            raise UiError(f"Error getting statefulset {name}: {e}") from e
        assert isinstance(sts, client.V1StatefulSet)
        return sts

    def _get_pod(
        self, sts: client.V1StatefulSet
    ) -> tuple[client.V1Pod, str, list[str]]:
        assert isinstance(sts.metadata, client.V1ObjectMeta)
        assert isinstance(sts.metadata.labels, dict)
        label_selector = f"app={sts.metadata.labels.get('app')}"
        pods = self.core_api.list_namespaced_pod(
            namespace=self.namespace,
            label_selector=label_selector,
        )
        if len(pods.items) == 0:
            raise UiError(f"No pods found for statefulset {sts.metadata.name}")
        container_names = [
            container.name
            for container in pods.items[0].spec.containers  # type: ignore
        ]
        return pods.items[0], pods.items[0].metadata.name, container_names

    def _get_restarts(self, sts: client.V1StatefulSet) -> int:
        try:
            pod, name = self._get_pod(sts)
            return pod.status.container_statuses[0].restart_count  # type: ignore
        except Exception:
            return -1

    def get_ioc_list(self) -> list[Ioc]:
        """Output a list of IOC pods running in a namespace"""
        iocs: list[Ioc] = []

        ret = self.apps_api.list_namespaced_stateful_set(self.namespace)
        for sts in ret.items:
            if self._is_ioc(sts):
                name: str = sts.metadata.labels.get("app", "no app label!")
                enabled: bool = sts.metadata.labels.get("enabled") != "false"
                restarts: int = self._get_restarts(sts)
                new_ioc = Ioc(name, enabled, restarts)
                iocs.append(new_ioc)

        return iocs

    def restart(self, ioc_name: str) -> str:
        _, name, _ = self._get_pod(self._get_sts(ioc_name))
        print(f"deleting pod {name}")
        self.core_api.delete_namespaced_pod(name=name, namespace=self.namespace)
        return f"restarting {ioc_name} ..."

    def log(self, ioc_name: str, previous: bool = False) -> str:
        try:
            pod, name, container_names = self._get_pod(self._get_sts(ioc_name))
            output = ""
            for container in container_names:
                log = self.core_api.read_namespaced_pod_log(
                    name=name,
                    namespace=self.namespace,
                    container=container,
                    previous=previous,
                )
                output += f"--- Log for container {container} ---\n{log}\n\n"
        except Exception as e:
            print(f"Error getting log for {ioc_name}: {e}")
            output = f"Error getting log for {ioc_name}"
        return output
