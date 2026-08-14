"""
brightness.py - Screen brightness control using screen-brightness-control (Windows only).
التحكم بسطوع الشاشة باستخدام screen-brightness-control (ويندوز فقط).
"""

import platform


def _check_windows():
    """Raise RuntimeError if not running on Windows."""
    if platform.system() != "Windows":
        raise RuntimeError("التحكم بالسطوع متاح على ويندوز فقط. / Brightness control is only available on Windows.")


def validate_brightness_level(level: int) -> int:
    """
    Validate that level is an integer in range [0, 100].

    Args:
        level: Brightness level to validate.

    Returns:
        The validated level as an integer.

    Raises:
        ValueError: If level is out of range.
        TypeError: If level is not an integer.
    """
    if not isinstance(level, int) or isinstance(level, bool):
        raise TypeError(f"مستوى السطوع يجب أن يكون عددًا صحيحًا / Brightness level must be an integer, got {type(level).__name__}")
    if not 0 <= level <= 100:
        raise ValueError(f"مستوى السطوع يجب أن يكون بين 0 و100 / Brightness level must be between 0 and 100, got {level}")
    return level


def set_brightness(level: int) -> None:
    """
    Set the screen brightness.

    Args:
        level: Desired brightness level (0–100).

    Raises:
        RuntimeError: On non-Windows platforms or when no compatible display is found.
        ValueError: If level is out of range.
    """
    _check_windows()
    validate_brightness_level(level)
    try:
        import screen_brightness_control as sbc
        sbc.set_brightness(level)
        print(f"✅ تم ضبط السطوع على {level}% / Brightness set to {level}%")
    except Exception as exc:
        print(f"❌ خطأ في ضبط السطوع: {exc} / Error setting brightness: {exc}")


def get_brightness() -> int:
    """
    Get the current screen brightness level (0–100).

    Returns:
        Current brightness as an integer percentage, or -1 on error.

    Raises:
        RuntimeError: On non-Windows platforms.
    """
    _check_windows()
    try:
        import screen_brightness_control as sbc
        result = sbc.get_brightness()
        # Returns a list; take the first display's value.
        if isinstance(result, list):
            return int(result[0])
        return int(result)
    except Exception as exc:
        print(f"❌ خطأ في قراءة السطوع: {exc} / Error getting brightness: {exc}")
        return -1
