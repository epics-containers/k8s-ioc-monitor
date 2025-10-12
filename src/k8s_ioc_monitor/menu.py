from nicegui import app, ui


def menu() -> None:
    with ui.row(align_items="center"):
        ui.link("Home", "/").classes(replace="text-white")
        ui.link("Log", "/log").classes(replace="text-white")

        ui.checkbox("dark").bind_value(app.storage.user, "dark_mode")
