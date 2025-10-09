"""Interface for ``python -m k8s_ioc_monitor``."""

from argparse import ArgumentParser
from collections.abc import Sequence

import uvicorn

from . import __version__

__all__ = ["main"]


def main(args: Sequence[str] | None = None) -> None:
    """Argument parser for the CLI."""
    parser = ArgumentParser()
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=__version__,
    )
    parser.parse_args(args)

    uvicorn.run("k8s_ioc_monitor.web:ioc_monitor", log_level="info", reload=True)


if __name__ == "__main__":
    main()
