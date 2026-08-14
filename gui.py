#!/usr/bin/env python3
"""
gui.py - Tkinter GUI for the PC Control application (Windows only).
واجهة رسومية بـ tkinter لبرنامج التحكم بالكمبيوتر (ويندوز فقط).

Usage / الاستخدام:
    python gui.py
"""

import platform
import sys
import tkinter as tk
from tkinter import messagebox, ttk

IS_WINDOWS = platform.system() == "Windows"


def _warn(msg: str):
    messagebox.showwarning("تحذير / Warning", msg)


def _info(msg: str):
    messagebox.showinfo("معلومة / Info", msg)


def _error(msg: str):
    messagebox.showerror("خطأ / Error", msg)


class PCControlApp(tk.Tk):
    """Main Tkinter application window."""

    def __init__(self):
        super().__init__()
        self.title("🖥️ التحكم بالكمبيوتر / PC Control")
        self.resizable(False, False)
        self.configure(bg="#1e1e2e")
        self._build_ui()

    # ── UI Build ────────────────────────────────────────────────────────────

    def _build_ui(self):
        pad = {"padx": 10, "pady": 6}

        # ── Volume ──────────────────────────────────────────────────────────
        volume_frame = ttk.LabelFrame(self, text="🔊 الصوت / Volume", padding=10)
        volume_frame.pack(fill="x", **pad)

        self.volume_var = tk.IntVar(value=50)
        volume_slider = ttk.Scale(volume_frame, from_=0, to=100, variable=self.volume_var,
                                  orient="horizontal", length=250,
                                  command=lambda v: self._set_volume_label(v))
        volume_slider.pack(side="left")
        self.volume_label = ttk.Label(volume_frame, text="50%", width=5)
        self.volume_label.pack(side="left", padx=4)
        ttk.Button(volume_frame, text="ضبط / Set", command=self._apply_volume).pack(side="left", padx=4)
        ttk.Button(volume_frame, text="🔇 كتم / Mute", command=self._mute).pack(side="left", padx=2)
        ttk.Button(volume_frame, text="🔊 إلغاء كتم / Unmute", command=self._unmute).pack(side="left", padx=2)

        # ── Brightness ──────────────────────────────────────────────────────
        bright_frame = ttk.LabelFrame(self, text="💡 السطوع / Brightness", padding=10)
        bright_frame.pack(fill="x", **pad)

        self.bright_var = tk.IntVar(value=75)
        bright_slider = ttk.Scale(bright_frame, from_=0, to=100, variable=self.bright_var,
                                  orient="horizontal", length=250,
                                  command=lambda v: self._set_bright_label(v))
        bright_slider.pack(side="left")
        self.bright_label = ttk.Label(bright_frame, text="75%", width=5)
        self.bright_label.pack(side="left", padx=4)
        ttk.Button(bright_frame, text="ضبط / Set", command=self._apply_brightness).pack(side="left", padx=4)

        # ── Network ─────────────────────────────────────────────────────────
        net_frame = ttk.LabelFrame(self, text="📶 الشبكة / Network", padding=10)
        net_frame.pack(fill="x", **pad)

        self.iface_var = tk.StringVar(value="Wi-Fi")
        ttk.Label(net_frame, text="الواجهة / Interface:").pack(side="left")
        ttk.Entry(net_frame, textvariable=self.iface_var, width=12).pack(side="left", padx=4)
        ttk.Button(net_frame, text="✅ تفعيل / Enable", command=self._enable_wifi).pack(side="left", padx=4)
        ttk.Button(net_frame, text="🚫 تعطيل / Disable", command=self._disable_wifi).pack(side="left", padx=4)
        ttk.Button(net_frame, text="📊 الحالة / Status", command=self._net_status).pack(side="left", padx=4)

        # ── Power ────────────────────────────────────────────────────────────
        power_frame = ttk.LabelFrame(self, text="⚡ الطاقة / Power", padding=10)
        power_frame.pack(fill="x", **pad)

        ttk.Label(power_frame, text="دقائق الإيقاف / Shutdown delay (min):").pack(side="left")
        self.shutdown_delay_var = tk.IntVar(value=0)
        ttk.Spinbox(power_frame, from_=0, to=120, textvariable=self.shutdown_delay_var, width=5).pack(side="left", padx=4)
        ttk.Button(power_frame, text="⏹ إيقاف / Shutdown", command=self._shutdown).pack(side="left", padx=4)
        ttk.Button(power_frame, text="🔄 إعادة تشغيل / Restart", command=self._restart).pack(side="left", padx=4)
        ttk.Button(power_frame, text="💤 سكون / Sleep", command=self._sleep).pack(side="left", padx=4)
        ttk.Button(power_frame, text="❌ إلغاء / Cancel shutdown", command=self._cancel_shutdown).pack(side="left", padx=4)

        # ── System Info ──────────────────────────────────────────────────────
        info_frame = ttk.LabelFrame(self, text="📊 معلومات النظام / System Info", padding=10)
        info_frame.pack(fill="x", **pad)

        self.info_text = tk.Text(info_frame, height=6, state="disabled", bg="#2e2e3e", fg="#cdd6f4",
                                 font=("Consolas", 10))
        self.info_text.pack(fill="x")
        ttk.Button(info_frame, text="🔄 تحديث / Refresh", command=self._refresh_sysinfo).pack(pady=4)

        if not IS_WINDOWS:
            tk.Label(self, text="⚠️ بعض الميزات تعمل على ويندوز فقط / Some features are Windows-only.",
                     fg="orange", bg="#1e1e2e").pack(pady=4)

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _set_volume_label(self, val):
        self.volume_label.config(text=f"{int(float(val))}%")

    def _set_bright_label(self, val):
        self.bright_label.config(text=f"{int(float(val))}%")

    # ── Actions ──────────────────────────────────────────────────────────────

    def _apply_volume(self):
        if not IS_WINDOWS:
            _warn("هذه الميزة تعمل على ويندوز فقط / Windows only."); return
        from pc_control.volume import set_volume
        try:
            set_volume(int(self.volume_var.get()))
        except Exception as e:
            _error(str(e))

    def _mute(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.volume import mute
        try:
            mute()
        except Exception as e:
            _error(str(e))

    def _unmute(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.volume import unmute
        try:
            unmute()
        except Exception as e:
            _error(str(e))

    def _apply_brightness(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.brightness import set_brightness
        try:
            set_brightness(int(self.bright_var.get()))
        except Exception as e:
            _error(str(e))

    def _enable_wifi(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.network import enable_wifi
        try:
            enable_wifi(self.iface_var.get() or "Wi-Fi")
            _info("✅ تم تفعيل الواي فاي / Wi-Fi enabled")
        except Exception as e:
            _error(str(e))

    def _disable_wifi(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.network import disable_wifi
        try:
            disable_wifi(self.iface_var.get() or "Wi-Fi")
            _info("🚫 تم تعطيل الواي فاي / Wi-Fi disabled")
        except Exception as e:
            _error(str(e))

    def _net_status(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.network import get_network_status
        status = get_network_status()
        if status["error"]:
            _error(status["error"])
        else:
            _info("\n".join(status["interfaces"]) or "لا توجد معلومات / No info")

    def _shutdown(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.power import shutdown, validate_shutdown_delay
        try:
            minutes = self.shutdown_delay_var.get()
            validate_shutdown_delay(minutes)
            if messagebox.askyesno("تأكيد / Confirm", f"إيقاف التشغيل بعد {minutes} دقيقة؟ / Shutdown in {minutes} min?"):
                shutdown(minutes)
        except Exception as e:
            _error(str(e))

    def _restart(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.power import restart
        if messagebox.askyesno("تأكيد / Confirm", "هل تريد إعادة التشغيل؟ / Restart now?"):
            restart()

    def _sleep(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.power import sleep
        sleep()

    def _cancel_shutdown(self):
        if not IS_WINDOWS:
            _warn("Windows only."); return
        from pc_control.power import cancel_shutdown
        cancel_shutdown()

    def _refresh_sysinfo(self):
        from pc_control.sysinfo import get_system_info
        info = get_system_info()
        lines = [
            f"🖥️  CPU:      {info['cpu_percent']}%",
            f"💾  RAM:      {info['ram_percent']}%",
        ]
        if info['disk_percent'] is not None:
            lines.append(f"💿  Disk:     {info['disk_percent']}%")
        else:
            lines.append("💿  Disk:     N/A")
        if info['battery_percent'] is not None:
            ch = "🔌 Charging" if info['battery_charging'] else "🔋 Not charging"
            lines.append(f"🔋  Battery:  {info['battery_percent']:.1f}% — {ch}")
        else:
            lines.append("🔋  Battery:  N/A")

        self.info_text.config(state="normal")
        self.info_text.delete("1.0", "end")
        self.info_text.insert("end", "\n".join(lines))
        self.info_text.config(state="disabled")


def main():
    """Launch the GUI application."""
    app = PCControlApp()
    app.mainloop()


if __name__ == "__main__":
    main()
