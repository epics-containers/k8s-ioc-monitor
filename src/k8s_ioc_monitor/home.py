from nicegui import ui

from k8s_ioc_monitor.buttons import ActionButton, LogButton
from k8s_ioc_monitor.data import user_data
from k8s_ioc_monitor.k8s import K8sIocs
from k8s_ioc_monitor.theme import frame


@ui.page("/log")
def ioc_log():
    with frame("Logging"):
        ui.button("Back", on_click=lambda: ui.navigate.to("/"))
        ui.markdown(f"```\n{user_data.current_log}\n```")
        ui.button("Back", on_click=lambda: ui.navigate.to("/"))

        ui.dark_mode().bind_value(user_data, "dark_mode")


@ui.page("/")
def ioc_list():
    k8s = K8sIocs(namespace="hgv27681")
    user_data.namespace = k8s.namespace
    iocs = k8s.get_ioc_list()

    with frame("IOC Monitoring"):
        with ui.grid(columns=3):
            for ioc in iocs:
                ui.markdown(ioc.name).classes("text-bold")
                ActionButton(ioc, k8s.restart, "Restart", do_verify=True)
                LogButton(ioc, k8s.log, "Log", do_verify=False)

        ui.dark_mode().bind_value(user_data, "dark_mode")


ui.run()
