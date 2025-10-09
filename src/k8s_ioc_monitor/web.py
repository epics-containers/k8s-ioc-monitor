from fastapi import FastAPI
from nicegui import app, ui

from .get_ioc_list import get_iocs

ioc_monitor = FastAPI()


@ioc_monitor.get("/")
def get_root():
    return {"message": "Hello, FastAPI! Browse to /gui to see the NiceGUI app."}


@ui.page("/")
def show():
    ui.markdown("# IOC Monitor")

    iocs = get_iocs(namespace="hgv27681")

    for ioc in iocs:
        ui.markdown(f"### {ioc}")
        # ui.button("Restart", on_click=lambda ioc=ioc: print(f"Restarting {ioc}"))
    print(iocs)

    # NOTE dark mode will be persistent for each user across tabs and server restarts
    ui.dark_mode().bind_value(app.storage.user, "dark_mode")
    ui.checkbox("dark mode").bind_value(app.storage.user, "dark_mode")


ui.run_with(
    ioc_monitor,
    mount_path="/gui",
    storage_secret="global storage for all users",
)
