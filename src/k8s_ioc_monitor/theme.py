from contextlib import contextmanager

from nicegui import ui

from k8s_ioc_monitor.data import session_data
from k8s_ioc_monitor.k8s import K8sIocs
from k8s_ioc_monitor.menu import menu


@contextmanager
def frame(navigation_title: str):
    """Custom page frame to share the same styling and behaviour across all pages"""
    ui.colors(
        primary="#5C7DBA", secondary="#53B689", accent="#111B1E", positive="#53B689"
    )
    with ui.header():
        assert isinstance(session_data.k8s, K8sIocs), "k8s object uninitialised"
        # get list of CSS classes from https://tailwind.build/classes
        ui.label(session_data.k8s.namespace).classes("text-3xl")
        ui.space()
        ui.label(navigation_title).classes("text-3xl")
        ui.space()
        with ui.row():
            menu()
    with ui.column():
        yield
