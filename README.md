# مدیریت کارها (Todo / Task Manager)

پروژه اول درس **آزمایشگاه مهندسی نرم‌افزار** — برنامه خط فرمان (CLI) با Python برای مدیریت تسک‌ها با ذخیره‌سازی JSON.

## ویژگی‌ها

### فاز ۱ — CLI
- منوی متنی با ۷ گزینه (افزودن، نمایش، ویرایش، حذف، Import، Export، خروج)

### فاز ۲ — رابط گرافیکی (Premium UI)
- داشبورد وب با طراحی تاریک، گرادیان‌های بنفش/نیلی و افکت شیشه‌ای (Glassmorphism)
- انیمیشن‌های Framer Motion (ورود کارت‌ها، مودال، Toast، پس‌زمینه متحرک)
- آمار زنده (کل، در انتظار، انجام‌شده، عقب‌افتاده، اولویت بالا)
- فیلتر بر اساس وضعیت، اولویت و تگ
- افزودن / ویرایش / حذف / تیک انجام‌شده
- Import و Export همان فایل‌های JSON
- RTL و فونت Vazirmatn
- اعتبارسنجی ورودی (عنوان، اولویت، تاریخ، وضعیت)
- ذخیره خودکار در `data.json`
- فیلتر نمایش بر اساس وضعیت، اولویت و تگ
- Import از `import.json` با تخصیص شناسه یکتای جدید
- Export به `export.json`
- تست واحد با pytest

## ساختار پروژه

```
project1/
├── run.py                 # نقطه ورود CLI
├── run_web.py             # نقطه ورود UI + API
├── import.json            # فایل نمونه ورودی
├── data.json              # (پس از اجرا) داده‌های اصلی
├── export.json            # (پس از Export) خروجی
├── web/                   # React + Vite + Tailwind + Framer Motion
├── todo_manager/
│   ├── main.py            # راه‌اندازی CLI
│   ├── api.py             # REST API (FastAPI)
│   ├── cli.py             # رابط کاربری خط فرمان
│   ├── service.py         # منطق کسب‌وکار
│   ├── storage.py         # خواندن/نوشتن JSON
│   ├── validators.py      # اعتبارسنجی
│   └── models.py          # مدل داده Task
└── tests/                 # تست‌های pytest
```

## پیش‌نیاز

- Python 3.10 یا بالاتر
- برای نمایش صحیح فارسی در ترمینال ویندوز: `arabic-reshaper` و `python-bidi` (در `requirements.txt`)

### فارسی در ترمینال ویندوز

اگر حروف فارسی برعکس یا جدا نمایش داده می‌شوند:

1. وابستگی‌ها را نصب کنید: `pip install -r requirements.txt`
2. از **Windows Terminal** یا **PowerShell 7** استفاده کنید (بهتر از cmd قدیمی)
3. فونت ترمینال را روی یک فونت فارسی‌دار بگذارید (مثلاً `Cascadia Mono` یا `B Nazanin`)
4. برنامه را اجرا کنید: `python run.py` — تنظیم UTF-8 و RTL به‌صورت خودکار انجام می‌شود

## نصب و اجرا

```bash
cd project1
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python run.py                 # فاز ۱ — CLI
```

### فاز ۲ — UI وب

**حالت توسعه** (دو ترمینال):

```bash
# ترمینال ۱ — API
python run_web.py

# ترمینال ۲ — فرانت‌اند با Hot Reload
cd web
npm install
npm run dev
```

مرورگر: `http://localhost:5173`

**حالت production** (یک سرور):

```bash
cd web && npm install && npm run build
cd ..
python run_web.py
```

مرورگر: `http://127.0.0.1:8000`

## اجرای تست‌ها

```bash
pytest -v
```

## تحویل با Git

طبق دستور پروژه، پس از هر تغییر معنی‌دار commit بزنید:

```bash
git init
git add .
git commit -m "feat: add task storage layer"
# ... commitهای جداگانه برای هر بخش
```

## فیلدهای تسک

| فیلد | اجباری | توضیح |
|------|--------|--------|
| title | بله | حداقل ۳ کاراکتر |
| description | خیر | |
| priority | بله | `low`, `medium`, `high` |
| due_date | خیر | `YYYY-MM-DD` |
| tag | خیر | برچسب دسته‌بندی |
| id | خودکار | شناسه یکتا |
| status | خودکار | پیش‌فرض `todo` |
| created_at | خودکار | تاریخ ایجاد |

## مجوز

پروژه آموزشی — دانشگاه
