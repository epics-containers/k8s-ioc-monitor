import subprocess
import sys

from k8s_ioc_monitor import __version__


def test_cli_version():
    cmd = [sys.executable, "-m", "k8s_ioc_monitor", "--version"]
    assert subprocess.check_output(cmd).decode().strip() == __version__
