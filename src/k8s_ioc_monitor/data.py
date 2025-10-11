from dataclasses import dataclass

from k8s_ioc_monitor.k8s import Ioc, K8sIocs


@dataclass
class SessionData:
    current_ioc: Ioc
    k8s: K8sIocs | None = None
    dark_mode: bool = False
    previous_log: bool = False


session_data = SessionData(Ioc("dummy", False, 0))


def get_k8s() -> K8sIocs:
    k8s = session_data.k8s
    assert isinstance(k8s, K8sIocs), "k8s object unintialiased"
    return k8s
