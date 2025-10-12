from k8s_ioc_monitor.buttons import ActionButton, LogButton
from k8s_ioc_monitor.data import get_k8s, session_data
from k8s_ioc_monitor.exceptions import ui
from k8s_ioc_monitor.theme import frame


@ui.page("/log")
def ioc_log():
    def log_header():
        with ui.row():
            ui.button("Back", on_click=lambda: ui.navigate.to("/"))
            ui.checkbox("Previous log").bind_value(session_data, "previous_log").on(
                "click", show_log.refresh
            )

    @ui.refreshable
    def show_log():
        print("showning log for ", session_data.current_ioc.name)
        log = get_k8s().log(
            session_data.current_ioc, previous=session_data.previous_log
        )
        ui.markdown(f"```\n{log}\n```")

    # TODO: review use of session_data, would prefer tab based state
    with frame(f"Log for {session_data.current_ioc.name}"):
        session_data.previous_log = False
        log_header()
        show_log()
        log_header()

    ui.dark_mode().bind_value(session_data, "dark_mode")


def home():
    iocs = get_k8s().get_ioc_list()

    with frame("IOC Monitoring"):
        with ui.grid(columns=5).classes():
            for ioc in iocs:
                ui.markdown(ioc.name).classes("text-bold").style(
                    "font-size: 1.3em; position: relative; top: 0.2em;"
                )
                t, c = ("enabled", "green") if ioc.enabled else ("disabled", "red")
                ui.button(t, color=c).style("opacity: 50%")
                ui.button(f"Failures: {ioc.restarts}").style("opacity: 50%")
                ActionButton(ioc, get_k8s().restart, "Restart", do_verify=True)
                LogButton(ioc, get_k8s().log, "Log", do_verify=False)

        # TODO: review use of session_data, would prefer tab based state
        ui.dark_mode().bind_value(session_data, "dark_mode")
