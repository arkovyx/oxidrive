import os
import subprocess

from .ui import is_root


def run(cmd: str, wait: int = 15) -> str | None:
    """Run a command, returning stdout on success or None on failure."""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=wait,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return None
    except FileNotFoundError:
        return None
    except OSError:
        return None

    if result.returncode != 0:
        return None
    return result.stdout.strip()


def run_as_root(cmd: str, wait: int | None = None) -> int:
    """Run a command with sudo, returning the exit code."""
    full = cmd if is_root() else f"sudo {cmd}"
    try:
        result = subprocess.run(full, shell=True, text=True, timeout=wait)
    except subprocess.TimeoutExpired:
        return 124
    except FileNotFoundError:
        return 127
    except OSError:
        return 126
    return result.returncode


def fix_path(path: str) -> str:
    path = path.strip().strip('"').strip("'")
    path = os.path.expanduser(path)
    path = os.path.expandvars(path)
    return os.path.abspath(path)
