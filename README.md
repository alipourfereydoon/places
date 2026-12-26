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
