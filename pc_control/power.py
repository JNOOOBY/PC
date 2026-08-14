"""
power.py - Power management: shutdown, restart, sleep, cancel shutdown (Windows only).
إدارة الطاقة: إيقاف التشغيل، إعادة التشغيل، السكون، إلغاء الإيقاف (ويندوز فقط).
"""

import os
import platform
import subprocess


def _check_windows():
    """Raise RuntimeError if not running on Windows."""
    if platform.system() != "Windows":
        raise RuntimeError("إدارة الطاقة متاحة على ويندوز فقط. / Power management is only available on Windows.")


def validate_shutdown_delay(minutes: int) -> int:
    """
    Validate that minutes is a non-negative integer.

    Args:
        minutes: Delay in minutes.

    Returns:
        Validated minutes value.

    Raises:
        TypeError: If minutes is not an integer.
        ValueError: If minutes is negative.
    """
    if not isinstance(minutes, int) or isinstance(minutes, bool):
        raise TypeError(f"الوقت يجب أن يكون عددًا صحيحًا / Delay must be an integer, got {type(minutes).__name__}")
    if minutes < 0:
        raise ValueError(f"الوقت يجب أن يكون 0 أو أكثر / Delay must be >= 0, got {minutes}")
    return minutes


def shutdown(minutes: int = 0) -> None:
    """
    Schedule or immediately perform a system shutdown.

    Args:
        minutes: Delay before shutdown in minutes (0 = immediate).

    Raises:
        RuntimeError: On non-Windows platforms.
        ValueError: If minutes is negative.
    """
    _check_windows()
    validate_shutdown_delay(minutes)
    seconds = minutes * 60
    result = subprocess.run(["shutdown", "/s", "/t", str(seconds)], capture_output=True, text=True)
    if result.returncode == 0:
        if minutes == 0:
            print("⚠️ جارٍ إيقاف التشغيل الآن... / Shutting down now...")
        else:
            print(f"⏰ سيتم إيقاف التشغيل بعد {minutes} دقيقة / Shutdown scheduled in {minutes} minute(s)")
    else:
        print(f"❌ فشل إيقاف التشغيل: {result.stderr.strip()} / Shutdown failed: {result.stderr.strip()}")


def restart() -> None:
    """
    Immediately restart the system.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    result = subprocess.run(["shutdown", "/r", "/t", "0"], capture_output=True, text=True)
    if result.returncode == 0:
        print("🔄 جارٍ إعادة التشغيل... / Restarting...")
    else:
        print(f"❌ فشل إعادة التشغيل: {result.stderr.strip()} / Restart failed: {result.stderr.strip()}")


def sleep() -> None:
    """
    Put the system to sleep.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        print("💤 وضع السكون... / Going to sleep...")
    except Exception as exc:
        print(f"❌ خطأ في وضع السكون: {exc} / Error going to sleep: {exc}")


def cancel_shutdown() -> None:
    """
    Cancel a scheduled shutdown or restart.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    result = subprocess.run(["shutdown", "/a"], capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ تم إلغاء الإيقاف المجدول / Scheduled shutdown cancelled")
    else:
        print(f"❌ فشل الإلغاء (ربما لا يوجد إيقاف مجدول): {result.stderr.strip()} / Cancel failed (no shutdown scheduled?): {result.stderr.strip()}")
