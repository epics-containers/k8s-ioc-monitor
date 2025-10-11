from nicegui import ui

from k8s_ioc_monitor.buttons import ActionButton, LogButton
from k8s_ioc_monitor.data import user_data
from k8s_ioc_monitor.k8s import K8sIocs


@ui.page("/log")
def log():
    ui.button("Back", on_click=lambda: ui.navigate.to("/"))
    ui.markdown(f"```\n{user_data.current_log}\n```")
    ui.button("Back", on_click=lambda: ui.navigate.to("/"))


@ui.page("/")
def show():
    k8s = K8sIocs(namespace="hgv27681")
    iocs = k8s.get_ioc_list()

    ui.markdown(f"# {k8s.namespace} IOC Monitoring")

    with ui.grid(columns=3):
        for ioc in iocs:
            ui.markdown(f"**{ioc.name}**")
            ActionButton(ioc, k8s.restart, "Restart", do_verify=True)
            LogButton(ioc, k8s.log, "Log", do_verify=False)

    ui.dark_mode().bind_value(user_data, "dark_mode")
    ui.checkbox("dark mode").bind_value(user_data, "dark_mode")


ui.run()
