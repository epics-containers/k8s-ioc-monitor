from nicegui import ui

from k8s_ioc_monitor.k8s import K8sIocs


class UserSettings:
    dark_mode: bool = True


settings = UserSettings()


@ui.page("/")
def show():
    ui.markdown("# IOC Monitoring")

    k8s = K8sIocs(namespace="hgv27681")
    iocs = k8s.get_ioc_list()

    with ui.grid(columns=4):
        for ioc in iocs:
            ui.markdown(f"**{ioc.name}**")
            ui.button(
                "logs",
                on_click=lambda local_ioc=ioc: ui.notify(
                    f"restart ioc {local_ioc.name}"
                ),
            )
            ui.button("restart", on_click=ui.notify(f"restart ioc {ioc}"))
            label = "stop" if ioc.enabled else "start"
            ui.button(label, on_click=ui.notify(f"restart ioc {ioc.name}"))

    # NOTE dark mode will be persistent for each user across tabs and server restarts
    ui.dark_mode().bind_value(settings, "dark_mode")
    ui.checkbox("dark mode").bind_value(settings, "dark_mode")


ui.run()
