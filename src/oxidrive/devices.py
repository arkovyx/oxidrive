import os
import platform
import re

from .ui import say, cyan, red, yellow, dim, bold, green, reset
from .helpers import run


def _assert_linux() -> None:
    """Fail early if running on a non-Linux platform."""
    if platform.system() != "Linux":
        say("[!] oxidrive supports Linux only.", red)
        raise SystemExit(1)


def get_devices() -> list[dict]:
    _assert_linux()
    devices: list[dict] = []
    out = run("lsblk -dpno NAME,SIZE,TYPE,RM,MODEL 2>/dev/null")
    if not out:
        return devices

    for line in out.splitlines():
        bits = line.split(None, 4)
        if len(bits) < 4:
            continue

        name, size, kind, removable = bits[0], bits[1], bits[2], bits[3]
        model = bits[4].strip() if len(bits) > 4 else "Unknown"

        if kind != "disk" or removable != "1":
            continue
        if "loop" in name or name.startswith("/dev/sr"):
            continue

        devices.append({"path": name, "size": size, "model": model or "Unknown"})

    return devices

def show_devices() -> list[dict]:
    devices = get_devices()
    if not devices:
        say("")
        say("[!] no removable devices found.", yellow)
        return devices

    print()
    say("  available devices", cyan, True)
    say("  " + "-" * 60, dim)
    print("  " + bold + "IDX  DEVICE                SIZE        MODEL" + reset)
    say("  " + "-" * 60, dim)

    for i, d in enumerate(devices):
        num = str(i + 1)
        print("  " + green + "[" + num + "]" + reset + "  "
              + d["path"].ljust(20) + yellow + d["size"].ljust(12)
              + reset + d["model"])

    say("  " + "-" * 60, dim)
    return devices

def pick_device(value: str) -> str:
    if not value:
        return value
    devices = get_devices()
    if value.isdigit() and devices:
        idx = int(value) - 1
        if 0 <= idx < len(devices):
            return devices[idx]["path"]
    return value


def device_ok(path: str) -> bool:
    return os.path.exists(path)


def mounted_at(path: str) -> list[str]:
    out = run(f"lsblk -no MOUNTPOINT {path} 2>/dev/null")
    if not out:
        return []
    return [x.strip() for x in out.splitlines() if x.strip()]


def check_before_writing(path: str) -> bool:
    if not device_ok(path):
        say(f"  [!] device not found: {path}", red)
        return False

    mounts = mounted_at(path)
    if mounts:
        say(f"  [!] device is mounted at: {', '.join(mounts)}", red)
        say(f"      unmount first: sudo umount {mounts[0]}", yellow)
        return False

    root = run("findmnt -no SOURCE /")
    if root and root.startswith(path):
        say(f"  [!] {path} is your root disk. refusing.", red)
        return False

    return True
