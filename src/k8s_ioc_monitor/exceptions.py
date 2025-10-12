from nicegui import ui


class UiError(Exception):
    pass


def handle_exception(exception: Exception):
    if isinstance(exception, UiError):
        ui.notify(f"Error: {exception}", type="negative")
