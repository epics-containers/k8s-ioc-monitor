from nicegui import ui

from k8s_ioc_monitor.buttons import ActionButton, LogButton
from k8s_ioc_monitor.data import session_data
from k8s_ioc_monitor.k8s import K8sIocs
from k8s_ioc_monitor.theme import frame


@ui.page("/log")
def ioc_log():
    with frame("Logging"):
        ui.button("Back", on_click=lambda: ui.navigate.to("/"))
        ui.markdown(f"```\n{session_data.current_log}\n```")
        ui.button("Back", on_click=lambda: ui.navigate.to("/"))

        ui.dark_mode().bind_value(session_data, "dark_mode")


def home():
    k8s = session_data.k8s
    assert isinstance(k8s, K8sIocs), "k8s object unintialiased"
    iocs = k8s.get_ioc_list()

    with frame("IOC Monitoring"):
        with ui.grid(columns=5).classes():
            for ioc in iocs:
                ui.markdown(ioc.name).classes("text-bold").style("font-size: 1.3em;")
                if ioc.enabled:
                    ui.button("enabled", color="green").style("opacity: 50%")
                else:
                    ui.button("disabled", color="red").style("opacity: 50%")
                ui.button(f"Failures: {ioc.restarts}").style("opacity: 50%")
                ActionButton(ioc, k8s.restart, "Restart", do_verify=True)
                LogButton(ioc, k8s.log, "Log", do_verify=False)

        ui.dark_mode().bind_value(session_data, "dark_mode")
