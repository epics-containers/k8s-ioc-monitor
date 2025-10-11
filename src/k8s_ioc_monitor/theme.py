from contextlib import contextmanager

from menu import menu
from nicegui import ui

from k8s_ioc_monitor.data import user_data


@contextmanager
def frame(navigation_title: str):
    """Custom page frame to share the same styling and behavior across all pages"""
    ui.colors(
        primary="#5C7DBA", secondary="#53B689", accent="#111B1E", positive="#53B689"
    )
    with ui.header():
        # get list of CSS classes from https://tailwind.build/classes
        ui.label(user_data.namespace).classes("text-3xl")
        ui.space()
        ui.label(navigation_title).classes("text-3xl")
        ui.space()
        with ui.row():
            menu()
    with ui.column():
        yield
