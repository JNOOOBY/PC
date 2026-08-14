"""
sysinfo.py - System information: CPU, RAM, disk, battery using psutil.
معلومات النظام: المعالج، الذاكرة، القرص، البطارية باستخدام psutil.
"""

import psutil


def get_system_info() -> dict:
    """
    Collect and return system resource information.

    Returns:
        dict with keys:
            - 'cpu_percent' (float): CPU usage percentage.
            - 'ram_percent' (float): RAM usage percentage.
            - 'disk_percent' (float): Disk (root) usage percentage.
            - 'battery_percent' (float | None): Battery charge percentage, or None if unavailable.
            - 'battery_charging' (bool | None): True if charging, None if no battery.
    """
    info = {}

    info['cpu_percent'] = psutil.cpu_percent(interval=0.5)
    info['ram_percent'] = psutil.virtual_memory().percent

    try:
        info['disk_percent'] = psutil.disk_usage('/').percent
    except Exception:
        # On Windows use the system drive
        try:
            import os
            drive = os.environ.get("SystemDrive", "C:") + "\\"
            info['disk_percent'] = psutil.disk_usage(drive).percent
        except Exception:
            info['disk_percent'] = None

    battery = psutil.sensors_battery()
    if battery is not None:
        info['battery_percent'] = battery.percent
        info['battery_charging'] = battery.power_plugged
    else:
        info['battery_percent'] = None
        info['battery_charging'] = None

    return info


def print_system_info() -> None:
    """Print a formatted summary of current system resource usage."""
    info = get_system_info()
    print(f"🖥️  المعالج / CPU:      {info['cpu_percent']}%")
    print(f"💾  الذاكرة / RAM:     {info['ram_percent']}%")
    if info['disk_percent'] is not None:
        print(f"💿  القرص / Disk:      {info['disk_percent']}%")
    else:
        print("💿  القرص / Disk:      غير متاح / N/A")
    if info['battery_percent'] is not None:
        charging = "🔌 يشحن / Charging" if info['battery_charging'] else "🔋 لا يشحن / Not charging"
        print(f"🔋  البطارية / Battery: {info['battery_percent']:.1f}% — {charging}")
    else:
        print("🔋  البطارية / Battery: غير متاحة / N/A")
