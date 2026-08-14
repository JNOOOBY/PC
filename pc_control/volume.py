"""
volume.py - Master volume control using pycaw (Windows only).
التحكم بمستوى الصوت الرئيسي باستخدام pycaw (ويندوز فقط).
"""

import platform


def _get_volume_interface():
    """Return the IAudioEndpointVolume COM interface."""
    from ctypes import cast, POINTER
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    return volume


def _check_windows():
    """Raise RuntimeError if not running on Windows."""
    if platform.system() != "Windows":
        raise RuntimeError("التحكم بالصوت متاح على ويندوز فقط. / Volume control is only available on Windows.")


def validate_volume_level(level: int) -> int:
    """
    Validate that level is an integer in range [0, 100].

    Args:
        level: Volume level to validate.

    Returns:
        The validated level as an integer.

    Raises:
        ValueError: If level is out of range.
        TypeError: If level is not an integer.
    """
    if not isinstance(level, int) or isinstance(level, bool):
        raise TypeError(f"مستوى الصوت يجب أن يكون عددًا صحيحًا / Volume level must be an integer, got {type(level).__name__}")
    if not 0 <= level <= 100:
        raise ValueError(f"مستوى الصوت يجب أن يكون بين 0 و100 / Volume level must be between 0 and 100, got {level}")
    return level


def set_volume(level: int) -> None:
    """
    Set the master volume.

    Args:
        level: Desired volume level (0–100).

    Raises:
        RuntimeError: On non-Windows platforms.
        ValueError: If level is out of range.
    """
    _check_windows()
    validate_volume_level(level)
    try:
        volume = _get_volume_interface()
        volume.SetMasterVolumeLevelScalar(level / 100, None)
        print(f"✅ تم ضبط الصوت على {level}% / Volume set to {level}%")
    except Exception as exc:
        print(f"❌ خطأ في ضبط الصوت: {exc} / Error setting volume: {exc}")


def get_volume() -> int:
    """
    Get the current master volume level (0–100).

    Returns:
        Current volume as an integer percentage.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        volume = _get_volume_interface()
        return round(volume.GetMasterVolumeLevelScalar() * 100)
    except Exception as exc:
        print(f"❌ خطأ في قراءة الصوت: {exc} / Error getting volume: {exc}")
        return -1


def mute() -> None:
    """
    Mute the master volume.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        volume = _get_volume_interface()
        volume.SetMute(1, None)
        print("🔇 تم كتم الصوت / Volume muted")
    except Exception as exc:
        print(f"❌ خطأ في كتم الصوت: {exc} / Error muting: {exc}")


def unmute() -> None:
    """
    Unmute the master volume.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        volume = _get_volume_interface()
        volume.SetMute(0, None)
        print("🔊 تم إلغاء كتم الصوت / Volume unmuted")
    except Exception as exc:
        print(f"❌ خطأ في إلغاء الكتم: {exc} / Error unmuting: {exc}")
