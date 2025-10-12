from nicegui import app, ui

from k8s_ioc_monitor.data import get_k8s
from k8s_ioc_monitor.theme import frame


def log_header() -> None:
    with ui.row():
        ui.button("Back", on_click=lambda: ui.navigate.to("/"))
        ui.checkbox("Previous log").bind_value(app.storage.user, "previous_log").on(
            "click", show_log.refresh
        )


@ui.refreshable
def show_log(ioc_name: str) -> None:
    print("showning log for ", ioc_name, app.storage.user["previous_log"])
    log = get_k8s().log(ioc_name, previous=app.storage.user["previous_log"])
    ui.markdown(f"```\n{log}\n```")


def create_log() -> None:
    @ui.page("/log/{ioc_name}")
    def ioc_log(ioc_name: str):
        with frame(f"Log for {ioc_name}"):
            app.storage.user["previous_log"] = False
            log_header()
            show_log(ioc_name)
            log_header()

        ui.dark_mode().bind_value(app.storage.user, "dark_mode")
