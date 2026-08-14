# برنامج التحكم بالكمبيوتر — PC Control

<div dir="rtl">

## الوصف
برنامج Python للتحكم بإعدادات الكمبيوتر على نظام ويندوز.  
يشمل: الصوت، السطوع، الشبكة، الطاقة، ومعلومات النظام.

## المتطلبات
- Python 3.8+
- ويندوز (Windows 10/11)

## التثبيت
```bash
pip install -r requirements.txt
```

## طريقة التشغيل

### واجهة سطر الأوامر (CLI)
```bash
python main.py
```

### الواجهة الرسومية (GUI)
```bash
python gui.py
```

## الميزات
| الميزة | الوصف |
|--------|-------|
| 🔊 الصوت | ضبط مستوى الصوت (0–100)، كتم/إلغاء الكتم |
| 💡 السطوع | ضبط سطوع الشاشة (0–100) |
| 📶 الشبكة | تفعيل/تعطيل الواي فاي، عرض حالة الشبكة |
| ⚡ الطاقة | إيقاف/إعادة التشغيل، السكون، إلغاء الإيقاف المجدول |
| 📊 معلومات النظام | CPU، RAM، القرص، البطارية |

## ملاحظات مهمة
- بعض الميزات (مثل الشبكة) **تتطلب تشغيل البرنامج كمسؤول (Run as Administrator)**.
- البرنامج يعمل على **ويندوز فقط**؛ سيعطي رسالة خطأ واضحة على الأنظمة الأخرى.
- في حال عدم وجود بطارية أو شاشة تدعم ضبط السطوع، سيظهر إشعار مناسب.

</div>

---

## Description
A Python application to control Windows PC settings.  
Features: volume, brightness, network, power management, and system info.

## Requirements
- Python 3.8+
- Windows 10/11

## Installation
```bash
pip install -r requirements.txt
```

## How to Run

### CLI
```bash
python main.py
```

### GUI
```bash
python gui.py
```

## Features
| Feature | Description |
|---------|-------------|
| 🔊 Volume | Set master volume (0–100), mute/unmute |
| 💡 Brightness | Set screen brightness (0–100) |
| 📶 Network | Enable/disable Wi-Fi, show network status |
| ⚡ Power | Shutdown, restart, sleep, cancel scheduled shutdown |
| 📊 System Info | CPU %, RAM %, disk %, battery % and status |

## Important Notes
- Some features (e.g., network control) **require running as Administrator**.
- This app is **Windows-only**; on other platforms a clear error message is shown.
- If no battery or brightness-capable display is detected, a friendly message is shown.

## Project Structure
```
PC/
├── pc_control/
│   ├── __init__.py     # Package exports
│   ├── volume.py       # Volume control (pycaw)
│   ├── brightness.py   # Brightness control (screen-brightness-control)
│   ├── network.py      # Network control (netsh)
│   ├── power.py        # Power management
│   └── sysinfo.py      # System information (psutil)
├── tests/
│   └── test_validators.py  # Unit tests (platform-independent)
├── main.py             # CLI entry point
├── gui.py              # Tkinter GUI
├── requirements.txt
├── .gitignore
└── README.md
```
