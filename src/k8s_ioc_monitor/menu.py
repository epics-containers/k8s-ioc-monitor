from nicegui import ui

from k8s_ioc_monitor.data import session_data


def menu() -> None:
    with ui.row(align_items="center"):
        ui.link("Home", "/").classes(replace="text-white")
        ui.link("Log", "/log").classes(replace="text-white")

        ui.checkbox("dark").bind_value(session_data, "dark_mode")
