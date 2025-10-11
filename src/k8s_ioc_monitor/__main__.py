"""Interface for ``python -m k8s_ioc_monitor``."""

from argparse import ArgumentParser
from collections.abc import Sequence

from nicegui import ui

from k8s_ioc_monitor.data import session_data
from k8s_ioc_monitor.home import home
from k8s_ioc_monitor.k8s import K8sIocs

from . import __version__

__all__ = ["main"]


@ui.page("/")
def start():
    home()


def main(args: Sequence[str] | None = None) -> None:
    """Argument parser for the CLI."""
    parser = ArgumentParser()
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=__version__,
    )
    parser.add_argument("-d", "--darkmode", action="store_true")
    parser.add_argument("-n", "--namespace")
    parser.add_argument("-p", "--port", type=int, default=8080)
    params = parser.parse_args(args)

    k8s = K8sIocs(params.namespace)
    session_data.k8s = k8s
    session_data.dark_mode = params.darkmode

    # For UI dev, move to the root context and drop the reload argument
    ui.run(title="IOC Monitor", reload=False, port=params.port)


if __name__ == "__main__":
    main()
