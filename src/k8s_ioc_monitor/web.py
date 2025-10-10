from collections.abc import Callable

from nicegui import ui

from k8s_ioc_monitor.k8s import Ioc, K8sIocs


class UserData:
    dark_mode: bool = True
    current_log: str = ""


user_data = UserData()


class ActionButton(ui.button):
    def __init__(
        self, ioc: Ioc, action: Callable[[Ioc], str], *args, do_verify=False, **kwargs
    ) -> None:
        self._ioc = ioc
        self._action = action
        self._do_verify = do_verify
        super().__init__(*args, **kwargs)
        self.on("click", self.action)

    async def verify(self, msg: str) -> bool:
        with ui.dialog() as dialog, ui.card():
            ui.label(msg)
            with ui.row():
                ui.button("OK", on_click=lambda: dialog.submit(True))
                ui.button("Cancel", on_click=lambda: dialog.submit(False))
        return await dialog

    async def action(self) -> None:
        if await self.verify(f"{self.text} {self._ioc.name} ??"):
            user_data.current_log = self._action(self._ioc)


class LogButton(ActionButton):
    async def action(self) -> None:
        user_data.current_log = self._action(self._ioc)
        ui.navigate.to("/log")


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
