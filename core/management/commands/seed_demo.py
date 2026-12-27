
"""
بخش دوم — دادهٔ نمونه (Seed)

اجرا:
    python manage.py seed_demo

مقصدها و هتل‌ها و فعالیت‌ها و نوشته‌های وبلاگ را
با نام‌های انگلیسی/آلمانی/فارسی و تصاویر موجود در static/img/
در دیتابیس می‌سازد تا صفحهٔ اصلی از دیتابیس پر شود.
"""
from django.core.management.base import BaseCommand
from core.models import Activity, BlogPost, Destination, Hotel

DESTINATIONS = [
    ("bali", "Bali", "Bali", "بالی", "Indonesia", "Indonesien", "اندونزی", "popular1.webp"),
    ("borobudur", "Borobudur", "Borobudur", "بوروبودور", "Indonesia", "Indonesien", "اندونزی", "popular2.webp"),
    ("kuta-beach", "Kuta Beach", "Kuta Beach", "ساحل کوتا", "Indonesia", "Indonesien", "اندونزی", "popular3.webp"),
    ("bromo", "Bromo", "Bromo", "برومو", "Indonesia", "Indonesien", "اندونزی", "popular4.webp"),
    ("uluwatu", "Uluwatu", "Uluwatu", "اولوواتو", "Indonesia", "Indonesien", "اندونزی", "popular5.webp"),
    ("jakarta", "Jakarta", "Jakarta", "جاکارتا", "Indonesia", "Indonesien", "اندونزی", "popular6.webp"),
]

class Command(BaseCommand):
    help = "ساخت دادهٔ نمونه برای بخش دوم"
    def handle(self, *args, **options):
        dests = {}
        for i, (slug, en, de, fa, cen, cde, cfa, img) in enumerate(DESTINATIONS, 1):
            obj, _ = Destination.objects.update_or_create(slug=slug, defaults=dict(
                name_en=en, name_de=de, name_fa=fa, country_en=cen, country_de=cde, country_fa=cfa,
                image=img, order=i))
            dests[slug] = obj
        for i in range(1, 5):
            Hotel.objects.update_or_create(slug=f"hotel-{i}", defaults=dict(
                name_en=f"Hotel {i}", name_de=f"Hotel {i}", name_fa=f"هتل {i}",
                image=f"hotel{i}.webp", order=i, destination=dests["bali"],
                price_per_night=50 + i * 10, rating=4.5, stars=4))
            Activity.objects.update_or_create(slug=f"activity-{i}", defaults=dict(
                title_en=f"Activity {i}", title_de=f"Aktivität {i}", title_fa=f"فعالیت {i}",
                image=f"atcivity{i}.webp", order=i, destination=dests["bali"],
                duration_minutes=60 * i, price=20 * i))
        BlogPost.objects.update_or_create(slug="blog-1", defaults=dict(
            title_en="Exploring Bali", title_de="Bali entdecken", title_fa="کشف بالی",
            excerpt_en="Tips for your trip.", excerpt_de="Tipps für Ihre Reise.", excerpt_fa="نکته‌هایی برای سفر شما.",
            image="blog1.webp", order=1))
        BlogPost.objects.update_or_create(slug="blog-2", defaults=dict(
            title_en="Best beaches", title_de="Die besten Strände", title_fa="بهترین ساحل‌ها",
            excerpt_en="Beaches you must see.", excerpt_de="Strände, die Sie sehen müssen.", excerpt_fa="ساحل‌هایی که باید ببینید.",
            image="blog2.webp", order=2))
        self.stdout.write(self.style.SUCCESS("دادهٔ نمونه ساخته شد: 6 مقصد، 4 هتل، 4 فعالیت، 2 نوشته وبلاگ"))
