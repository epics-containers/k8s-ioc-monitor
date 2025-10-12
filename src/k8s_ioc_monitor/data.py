from dataclasses import dataclass

from k8s_ioc_monitor.k8s import K8sIocs


@dataclass
class SessionData:
    current_ioc_name: str = "none"
    k8s: K8sIocs | None = None
    previous_log: bool = False


session_data = SessionData()


def get_k8s() -> K8sIocs:
    k8s = session_data.k8s
    assert isinstance(k8s, K8sIocs), "k8s object unintialiased"
    return k8s
