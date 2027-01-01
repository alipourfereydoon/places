# 2rism — Places (Django Part 1)

بخش اول: تبدیل سایت استاتیک Vite به **Django** با پشتیبانی سه زبان **English / Deutsch / فارسی**.

## اجرا
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate  |  Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py compilemessages   # نیازمند gettext (msgfmt)
python manage.py runserver
```
سپس: http://127.0.0.1:8000/ (به زبان پیش‌فرض/مرورگر ریدایرکت می‌شود) — مسیرها: `/en/` `/de/` `/fa/`

## زبان‌ها
- دکمه‌های پرچم در هدر و منوی موبایل: 🇬🇧 انگلیسی، 🇩🇪 آلمانی، 🇮🇷 فارسی (با فایل SVG در `static/flags/`)
- فارسی: `dir=rtl` خودکار. ترجمه‌ها در `locale/<lang>/LC_MESSAGES/django.po`
- بعد از ویرایش متن‌ها: `python manage.py makemessages -l en -l de -l fa` سپس `compilemessages`

## آپلود در GitHub
```bash
git init && git add . && git commit -m "feat: Django part 1 - trilingual EN/DE/FA with flag switcher"
git branch -M main && git remote add origin <repo-url> && git push -u origin main
```

## بخش‌های بعدی (پیشنهادی)
1. مدل‌ها: Destination, Hotel, Activity, BlogPost + ادمین
2. صفحه جزئیات و جستجو/فیلتر
3. احراز هویت و پروفایل
4. رزرو و API


---

## بخش دوم — مدل‌ها و پنل ادمین (Part 2)

مدل‌های جدید در `core/models.py`: `Destination`، `Hotel`، `Activity`، `BlogPost`
همه با فیلدهای سه‌زبانه (`*_en` / `*_de` / `*_fa`) و property خودکار بر اساس زبان فعال.
در ادمین: فیلدها گروه‌بندی شده‌اند (English / Deutsch / فارسی).

### اجرا
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo        # دادهٔ نمونه: ۶ مقصد، ۴ هتل، ۴ فعالیت، ۲ وبلاگ
python manage.py createsuperuser  # ساخت کاربر مدیریت
python manage.py runserver
```

- پنل ادمین: http://127.0.0.1:8000/fa/admin/ (یا /en/admin/ ، /de/admin/)
- صفحهٔ اصلی حالا از دیتابیس پر می‌شود؛ اگر دیتابیس خالی باشد پیام «No items yet» دیده می‌شود.
- جزئیات: `/<lang>/destinations/<slug>/` ، `/<lang>/hotels/<slug>/` ، `/<lang>/activities/<slug>/` ، `/<lang>/blog/<slug>/`

### کامیت گیت‌هاب (پیشنهادی)
```
feat: add Part 2 - database models and Django admin

- Add Destination, Hotel, Activity and BlogPost models
- Trilingual fields (_en/_de/_fa) with language-aware properties
- Register all models in Django admin with grouped fieldsets
- Home page now reads destinations, hotels, activities and blog from DB
- Add detail/list pages and seed_demo management command
- Keep EN/DE/FA flag language switcher and Persian RTL layout
```


## Part 3
- Responsive fix: card classes restored; all images constrained (max-width:100%, aspect-ratio, width/height attrs, lazy loading); breakpoints 1024/700/480px in `static/css/responsive.css`.
- Search/filter: `/<lang>/destinations/?q=&country=&activity=` and `/<lang>/hotels/?q=&destination=&max_price=&min_rating=&stars=`.
- Auth: `/<lang>/accounts/signup/`, `/<lang>/accounts/login/`, `/<lang>/accounts/logout/` (Django auth, trilingual).
