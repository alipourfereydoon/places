
"""
بخش دوم — پنل ادمین جنگو (Django Admin)

همهٔ مدل‌ها اینجا ثبت می‌شوند تا از مسیر /admin/
بدون کدنویسی، داده وارد/ویرایش/حذف شود.
فیلدهای سه‌زبانه به‌صورت جداگانه در پنل دیده می‌شوند:
*_en (English) و *_de (Deutsch) و *_fa (فارسی)
"""
from django.contrib import admin
from .models import Activity, BlogPost, Destination, Hotel


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name_en", "country_en", "slug", "order", "is_published")
    list_filter = ("is_published", "country_en")
    search_fields = ("name_en", "name_de", "name_fa", "slug")
    prepopulated_fields = {"slug": ("name_en",)}
    fieldsets = (
        (None, {"fields": ("slug", "image", "is_published", "order")}),
        ("English", {"fields": ("name_en", "country_en", "description_en")}),
        ("Deutsch", {"fields": ("name_de", "country_de", "description_de")}),
        ("فارسی", {"fields": ("name_fa", "country_fa", "description_fa")}),
    )


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ("name_en", "destination", "price_per_night", "rating", "stars", "is_published")
    list_filter = ("is_published", "stars", "destination")
    search_fields = ("name_en", "name_de", "name_fa")
    prepopulated_fields = {"slug": ("name_en",)}


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("title_en", "destination", "duration_minutes", "price", "is_published")
    list_filter = ("is_published", "destination")
    search_fields = ("title_en", "title_de", "title_fa")
    prepopulated_fields = {"slug": ("title_en",)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title_en", "author", "published_at", "is_published")
    list_filter = ("is_published", "published_at")
    search_fields = ("title_en", "title_de", "title_fa")
    prepopulated_fields = {"slug": ("title_en",)}
    autocomplete_fields = ("author",)
