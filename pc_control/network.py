"""
network.py - Wi-Fi enable/disable and network status (Windows only).
التحكم بالواي فاي وحالة الشبكة (ويندوز فقط).
"""

import platform
import subprocess


def _check_windows():
    """Raise RuntimeError if not running on Windows."""
    if platform.system() != "Windows":
        raise RuntimeError("التحكم بالشبكة متاح على ويندوز فقط. / Network control is only available on Windows.")


def enable_wifi(interface: str = "Wi-Fi") -> None:
    """
    Enable the specified Wi-Fi network interface.

    Args:
        interface: Name of the network interface (default: "Wi-Fi").
                   Requires Administrator privileges.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        result = subprocess.run(
            ["netsh", "interface", "set", "interface", interface, "enable"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print(f"✅ تم تفعيل {interface} / {interface} enabled")
        else:
            print(f"❌ فشل تفعيل {interface}: {result.stderr.strip()} / Failed to enable {interface}: {result.stderr.strip()}")
    except Exception as exc:
        print(f"❌ خطأ: {exc} / Error: {exc}")


def disable_wifi(interface: str = "Wi-Fi") -> None:
    """
    Disable the specified Wi-Fi network interface.

    Args:
        interface: Name of the network interface (default: "Wi-Fi").
                   Requires Administrator privileges.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        result = subprocess.run(
            ["netsh", "interface", "set", "interface", interface, "disable"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print(f"✅ تم تعطيل {interface} / {interface} disabled")
        else:
            print(f"❌ فشل تعطيل {interface}: {result.stderr.strip()} / Failed to disable {interface}: {result.stderr.strip()}")
    except Exception as exc:
        print(f"❌ خطأ: {exc} / Error: {exc}")


def get_network_status() -> dict:
    """
    Return a dictionary describing current network interfaces and their status.

    Returns:
        dict with keys 'interfaces' (list of interface info strings) and 'error' (str or None).

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        result = subprocess.run(
            ["netsh", "interface", "show", "interface"],
            capture_output=True, text=True
        )
        lines = result.stdout.splitlines()
        interfaces = [line for line in lines if line.strip() and not line.startswith("-") and not line.startswith("Admin")]
        return {"interfaces": interfaces, "error": None}
    except Exception as exc:
        return {"interfaces": [], "error": str(exc)}
