from nicegui import app, ui

from k8s_ioc_monitor.buttons import ActionButton, LogButton
from k8s_ioc_monitor.data import get_k8s
from k8s_ioc_monitor.theme import frame


def create_home() -> None:
    @ui.page("/")
    async def home():
        iocs = get_k8s().get_ioc_list()
        # wait for a client to connect so we can use app.storage.tab
        await ui.context.client.connected()

        with frame("IOC Monitoring"):
            with ui.grid(columns=5).classes():
                for ioc in iocs:
                    ui.markdown(ioc.name).classes("text-bold").style(
                        "font-size: 1.3em; position: relative; top: 0.2em;"
                    )
                    t, c = ("enabled", "green") if ioc.enabled else ("disabled", "red")
                    ui.button(t, color=c).style("opacity: 50%")
                    ui.button(f"Failures: {ioc.restarts}").style("opacity: 50%")
                    ActionButton(ioc.name, get_k8s().restart, "Restart", do_verify=True)
                    LogButton(ioc.name, get_k8s().log, "Log", do_verify=False)

            ui.dark_mode().bind_value(app.storage.tab, "dark_mode")
