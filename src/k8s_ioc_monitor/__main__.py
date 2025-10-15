"""Interface for ``python -m k8s_ioc_monitor``."""

from argparse import ArgumentParser
from collections.abc import Sequence

from nicegui import app, ui

from k8s_ioc_monitor.data import session_data
from k8s_ioc_monitor.exceptions import handle_exception
from k8s_ioc_monitor.home import create_home
from k8s_ioc_monitor.k8s import K8sIocs
from k8s_ioc_monitor.log import create_log

from . import __version__

__all__ = ["main"]


app.on_exception(handle_exception)

# Create all the UI pages
create_home()
create_log()


def main(args: Sequence[str] | None = None) -> None:
    """Argument parser for the CLI."""
    parser = ArgumentParser()
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=__version__,
    )
    parser.add_argument("-d", "--dark_mode", action="store_true")
    parser.add_argument("-n", "--namespace")
    parser.add_argument("-p", "--port", type=int, default=8080)
    params = parser.parse_args(args)

    k8s = K8sIocs(params.namespace)
    session_data.k8s = k8s

    ui.run(title="IOC Monitor", reload=False, port=params.port, storage_secret="secret")
    app.storage.tab["dark_mode"] = params.dark_mode


# for ui live development uncomment these lines ()
# k8s = K8sIocs("hgv27681")
# session_data.k8s = k8s
# ui.run(title="IOC Monitor", storage_secret="secret")

if __name__ == "__main__":
    main()
