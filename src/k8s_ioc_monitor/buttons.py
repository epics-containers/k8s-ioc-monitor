from collections.abc import Callable

from nicegui import ui

from k8s_ioc_monitor.data import session_data
from k8s_ioc_monitor.k8s import Ioc


async def verify(msg: str) -> bool:
    with ui.dialog() as dialog, ui.card():
        ui.label(msg)
        with ui.row():
            ui.button("OK", on_click=lambda: dialog.submit(True))
            ui.button("Cancel", on_click=lambda: dialog.submit(False))
    return await dialog


class ActionButton(ui.button):
    def __init__(
        self, ioc: Ioc, action: Callable[[Ioc], str], *args, do_verify=False, **kwargs
    ) -> None:
        self._ioc = ioc
        self._action = action
        self._do_verify = do_verify
        super().__init__(*args, **kwargs)
        self.on("click", self.action)

    async def action(self) -> None:
        if not self._do_verify or await verify(f"{self.text} {self._ioc.name} ??"):
            ui.notify(f"{self.text} {self._ioc.name}")
            session_data.current_log = self._action(self._ioc)


class LogButton(ActionButton):
    async def action(self) -> None:
        session_data.current_log = self._action(self._ioc)
        ui.navigate.to("/log")
