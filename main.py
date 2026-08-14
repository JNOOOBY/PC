#!/usr/bin/env python3
"""
main.py - CLI entry point for the PC Control application.
نقطة الدخول لبرنامج التحكم بالكمبيوتر عبر سطر الأوامر.

Usage / الاستخدام:
    python main.py
"""

import platform
import sys

IS_WINDOWS = platform.system() == "Windows"


def _windows_only_warning():
    print("⚠️  هذه الميزة تعمل على ويندوز فقط / This feature is Windows-only.")


# ── Volume ──────────────────────────────────────────────────────────────────

def menu_volume():
    """Volume control sub-menu / قائمة التحكم بالصوت."""
    if not IS_WINDOWS:
        _windows_only_warning()
        return
    from pc_control.volume import set_volume, get_volume, mute, unmute, validate_volume_level
    print(f"\n🔊 مستوى الصوت الحالي / Current volume: {get_volume()}%")
    print("1. ضبط الصوت / Set volume")
    print("2. كتم الصوت / Mute")
    print("3. إلغاء الكتم / Unmute")
    print("0. رجوع / Back")
    choice = input("اختر / Choose: ").strip()
    if choice == "1":
        try:
            level = int(input("أدخل مستوى الصوت (0-100) / Enter volume (0-100): "))
            validate_volume_level(level)
            set_volume(level)
        except (ValueError, TypeError) as e:
            print(f"❌ {e}")
    elif choice == "2":
        mute()
    elif choice == "3":
        unmute()


# ── Brightness ──────────────────────────────────────────────────────────────

def menu_brightness():
    """Brightness control sub-menu / قائمة التحكم بالسطوع."""
    if not IS_WINDOWS:
        _windows_only_warning()
        return
    from pc_control.brightness import set_brightness, get_brightness, validate_brightness_level
    print(f"\n💡 السطوع الحالي / Current brightness: {get_brightness()}%")
    try:
        level = int(input("أدخل مستوى السطوع (0-100) / Enter brightness (0-100): "))
        validate_brightness_level(level)
        set_brightness(level)
    except (ValueError, TypeError) as e:
        print(f"❌ {e}")


# ── Network ─────────────────────────────────────────────────────────────────

def menu_network():
    """Network control sub-menu / قائمة التحكم بالشبكة."""
    if not IS_WINDOWS:
        _windows_only_warning()
        return
    from pc_control.network import enable_wifi, disable_wifi, get_network_status
    print("\n📶 قائمة الشبكة / Network menu")
    print("1. تفعيل الواي فاي / Enable Wi-Fi")
    print("2. تعطيل الواي فاي / Disable Wi-Fi")
    print("3. حالة الشبكة / Network status")
    print("0. رجوع / Back")
    choice = input("اختر / Choose: ").strip()
    if choice == "1":
        iface = input("اسم الواجهة (اتركه فارغًا لـ Wi-Fi) / Interface name (leave blank for Wi-Fi): ").strip() or "Wi-Fi"
        enable_wifi(iface)
    elif choice == "2":
        iface = input("اسم الواجهة (اتركه فارغًا لـ Wi-Fi) / Interface name (leave blank for Wi-Fi): ").strip() or "Wi-Fi"
        disable_wifi(iface)
    elif choice == "3":
        status = get_network_status()
        if status["error"]:
            print(f"❌ {status['error']}")
        else:
            for line in status["interfaces"]:
                print(line)


# ── Power ───────────────────────────────────────────────────────────────────

def menu_power():
    """Power management sub-menu / قائمة إدارة الطاقة."""
    if not IS_WINDOWS:
        _windows_only_warning()
        return
    from pc_control.power import shutdown, restart, sleep, cancel_shutdown, validate_shutdown_delay
    print("\n⚡ قائمة الطاقة / Power menu")
    print("1. إيقاف التشغيل / Shutdown")
    print("2. إعادة التشغيل / Restart")
    print("3. وضع السكون / Sleep")
    print("4. إلغاء الإيقاف المجدول / Cancel scheduled shutdown")
    print("0. رجوع / Back")
    choice = input("اختر / Choose: ").strip()
    if choice == "1":
        try:
            minutes = int(input("بعد كم دقيقة؟ (0 = فوري) / Delay in minutes? (0 = now): "))
            validate_shutdown_delay(minutes)
            shutdown(minutes)
        except (ValueError, TypeError) as e:
            print(f"❌ {e}")
    elif choice == "2":
        confirm = input("هل أنت متأكد؟ (y/n) / Are you sure? (y/n): ").strip().lower()
        if confirm == "y":
            restart()
    elif choice == "3":
        sleep()
    elif choice == "4":
        cancel_shutdown()


# ── System Info ─────────────────────────────────────────────────────────────

def menu_sysinfo():
    """Display system information / عرض معلومات النظام."""
    from pc_control.sysinfo import print_system_info
    print()
    print_system_info()


# ── Main loop ────────────────────────────────────────────────────────────────

def main():
    """Main CLI loop / الحلقة الرئيسية لسطر الأوامر."""
    print("=" * 45)
    print("🖥️  برنامج التحكم بالكمبيوتر / PC Control")
    if not IS_WINDOWS:
        print("⚠️  ملاحظة: بعض الميزات تعمل على ويندوز فقط.")
        print("⚠️  Note: Some features require Windows.")
    print("=" * 45)

    while True:
        print("\n===== القائمة الرئيسية / Main Menu =====")
        print("1. 🔊 التحكم بالصوت / Volume control")
        print("2. 💡 التحكم بالسطوع / Brightness control")
        print("3. 📶 إعدادات الشبكة / Network settings")
        print("4. ⚡ إدارة الطاقة / Power management")
        print("5. 📊 معلومات النظام / System info")
        print("0. ❌ خروج / Exit")

        choice = input("\nاختر / Choose: ").strip()

        if choice == "1":
            menu_volume()
        elif choice == "2":
            menu_brightness()
        elif choice == "3":
            menu_network()
        elif choice == "4":
            menu_power()
        elif choice == "5":
            menu_sysinfo()
        elif choice == "0":
            print("وداعًا! / Goodbye!")
            sys.exit(0)
        else:
            print("❌ اختيار غير صالح / Invalid choice")


if __name__ == "__main__":
    main()
