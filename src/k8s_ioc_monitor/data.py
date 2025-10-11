from dataclasses import dataclass

from k8s_ioc_monitor.k8s import K8sIocs


@dataclass
class SessionData:
    k8s: K8sIocs
    dark_mode: bool = False
    current_log: str = ""


session_data = SessionData(K8sIocs("none"))
