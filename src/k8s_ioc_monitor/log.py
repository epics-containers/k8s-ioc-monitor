from nicegui import app, ui

from k8s_ioc_monitor.data import get_k8s
from k8s_ioc_monitor.theme import frame


@ui.refreshable
async def show_log(ioc_name: str) -> None:
    await ui.context.client.connected()
    print("showing log for ", ioc_name, app.storage.tab["previous_log"])
    log = get_k8s().log(ioc_name, previous=app.storage.tab["previous_log"])
    ui.markdown(f"```\n{log}\n```")


def log_header() -> None:
    with ui.row():
        ui.button("Back", on_click=lambda: ui.navigate.to("/"))
        ui.checkbox("Previous log").bind_value(app.storage.tab, "previous_log").on(
            "click", show_log.refresh
        )


def create_log() -> None:
    @ui.page("/log/{ioc_name}")
    async def ioc_log(ioc_name: str):
        await ui.context.client.connected()
        ui.dark_mode().bind_value(app.storage.tab, "dark_mode")

        with frame(f"Log for {ioc_name}"):
            app.storage.tab["previous_log"] = False
            log_header()
            await show_log(ioc_name)
            log_header()
