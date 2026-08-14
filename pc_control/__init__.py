"""
pc_control - Python package for Windows PC settings control.
حزمة Python للتحكم بإعدادات الكمبيوتر على ويندوز.
"""

from .volume import set_volume, get_volume, mute, unmute
from .brightness import set_brightness, get_brightness
from .network import enable_wifi, disable_wifi, get_network_status
from .power import shutdown, restart, sleep, cancel_shutdown
from .sysinfo import get_system_info

__all__ = [
    "set_volume", "get_volume", "mute", "unmute",
    "set_brightness", "get_brightness",
    "enable_wifi", "disable_wifi", "get_network_status",
    "shutdown", "restart", "sleep", "cancel_shutdown",
    "get_system_info",
]
