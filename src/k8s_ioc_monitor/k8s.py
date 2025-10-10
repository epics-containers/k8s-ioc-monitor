#!/usr/bin/env python

"""
Prints a list of cluster IPs or DNS names of IOCs running in the current namespace.
"""

from dataclasses import dataclass

from kubernetes import client, config


@dataclass
class Ioc:
    name: str
    pod_name: str
    enabled: bool


class K8sIocs:
    """
    A class to manage a connection to the k8s API and do basic monitoring and
    management of EPICS IOCs
    """

    def __init__(self, namespace: str | None = None):
        # configure K8S and make a Core API client
        try:
            config.load_incluster_config()
            self.in_cluster = True
        except config.ConfigException:
            config.load_kube_config()
            self.in_cluster = False
        self.v1 = client.CoreV1Api()

        # choose the namespace to search for IOCs in
        if namespace is not None:
            self.ioc_namespace = namespace
        else:
            ns_path = "/var/run/secrets/kubernetes.io/serviceaccount/namespace"
            with open(ns_path) as f:
                self.ioc_namespace = f.read().strip()

    def _is_ioc(self, resource) -> bool:
        return resource.metadata.labels is not None and (
            "is_ioc" in resource.metadata.labels or "ioc" in resource.metadata.labels
        )

    def get_ioc_list(self) -> list[Ioc]:
        """Output a list cluster addresses of IOCs running in a namespace

        Args:
            v1: kubernetes client
            namespace: namespace to get the IOCs from
        """
        iocs: list[Ioc] = []

        ret = self.v1.list_namespaced_pod(self.ioc_namespace)
        for pod in ret.items:
            if self._is_ioc(pod):
                name: str = pod.metadata.labels.get("app", "no app label!")
                enabled: bool = pod.metadata.labels.get("enabled", True)
                pod_name: str = pod.metadata.name
                new_ioc = Ioc(name, pod_name, enabled)
                iocs.append(new_ioc)

        return iocs

    def restart(self, name: str):
        pass
