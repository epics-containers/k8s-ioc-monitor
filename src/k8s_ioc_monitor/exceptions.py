from nicegui import ui


class UiError(Exception):
    pass


# this is not working but it used to - not sure what has changed
def handle_exception(exception: Exception):
    if isinstance(exception, UiError):
        ui.notify(f"Error: {exception}", type="negative")
