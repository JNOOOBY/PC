"""
tests/test_validators.py - Unit tests for pure-logic validation functions.
These tests do not require Windows or any hardware and can run on any OS.
"""

import pytest

from pc_control.volume import validate_volume_level
from pc_control.brightness import validate_brightness_level
from pc_control.power import validate_shutdown_delay


# ── Volume validation ────────────────────────────────────────────────────────

class TestValidateVolumeLevel:
    def test_valid_boundaries(self):
        assert validate_volume_level(0) == 0
        assert validate_volume_level(50) == 50
        assert validate_volume_level(100) == 100

    def test_too_low_raises(self):
        with pytest.raises(ValueError):
            validate_volume_level(-1)

    def test_too_high_raises(self):
        with pytest.raises(ValueError):
            validate_volume_level(101)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError):
            validate_volume_level(50.5)

    def test_string_raises(self):
        with pytest.raises(TypeError):
            validate_volume_level("50")

    def test_bool_raises(self):
        with pytest.raises(TypeError):
            validate_volume_level(True)


# ── Brightness validation ────────────────────────────────────────────────────

class TestValidateBrightnessLevel:
    def test_valid_boundaries(self):
        assert validate_brightness_level(0) == 0
        assert validate_brightness_level(75) == 75
        assert validate_brightness_level(100) == 100

    def test_too_low_raises(self):
        with pytest.raises(ValueError):
            validate_brightness_level(-1)

    def test_too_high_raises(self):
        with pytest.raises(ValueError):
            validate_brightness_level(101)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError):
            validate_brightness_level(80.0)

    def test_string_raises(self):
        with pytest.raises(TypeError):
            validate_brightness_level("100")

    def test_bool_raises(self):
        with pytest.raises(TypeError):
            validate_brightness_level(False)


# ── Shutdown delay validation ─────────────────────────────────────────────────

class TestValidateShutdownDelay:
    def test_valid_zero(self):
        assert validate_shutdown_delay(0) == 0

    def test_valid_positive(self):
        assert validate_shutdown_delay(10) == 10

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            validate_shutdown_delay(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError):
            validate_shutdown_delay(5.5)

    def test_string_raises(self):
        with pytest.raises(TypeError):
            validate_shutdown_delay("5")

    def test_bool_raises(self):
        with pytest.raises(TypeError):
            validate_shutdown_delay(True)


# ── Windows guard (platform check) ───────────────────────────────────────────

class TestWindowsGuard:
    """
    Ensure that OS-gated functions raise RuntimeError on non-Windows.
    We mock platform.system to return 'Linux' in each sub-module.
    """

    def test_set_volume_non_windows(self, monkeypatch):
        import pc_control.volume as vol_mod
        monkeypatch.setattr(vol_mod.platform, "system", lambda: "Linux")
        with pytest.raises(RuntimeError):
            vol_mod.set_volume(50)

    def test_set_brightness_non_windows(self, monkeypatch):
        import pc_control.brightness as br_mod
        monkeypatch.setattr(br_mod.platform, "system", lambda: "Linux")
        with pytest.raises(RuntimeError):
            br_mod.set_brightness(50)

    def test_enable_wifi_non_windows(self, monkeypatch):
        import pc_control.network as net_mod
        monkeypatch.setattr(net_mod.platform, "system", lambda: "Linux")
        with pytest.raises(RuntimeError):
            net_mod.enable_wifi()

    def test_shutdown_non_windows(self, monkeypatch):
        import pc_control.power as pow_mod
        monkeypatch.setattr(pow_mod.platform, "system", lambda: "Linux")
        with pytest.raises(RuntimeError):
            pow_mod.shutdown(0)
