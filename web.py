from nicegui import ui


class UserSettings:
    dark_mode: bool = False


settings = UserSettings()


@ui.page("/")
def show():
    ui.label("Hello, NiceGUI!")

    # NOTE dark mode will be persistent for each user across tabs and server restarts
    ui.dark_mode().bind_value(settings, "dark_mode")
    ui.checkbox("dark mode").bind_value(settings, "dark_mode")


ui.run()
