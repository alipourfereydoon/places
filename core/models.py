
"""
بخش دوم — مدل‌های پایگاه‌داده (Database Models)

مدل‌ها:
- Destination : مقصدهای محبوب (نام سه‌زبانه، اسلاگ، تصویر، کشور، ترتیب)
- Hotel       : هتل‌ها و رستوران‌ها (متصل به Destination، قیمت، امتیاز، ستاره)
- Activity    : فعالیت‌ها (متصل به Destination، مدت، قیمت)
- BlogPost    : نوشته‌های وبلاگ (عنوان/متن سه‌زبانه، نویسنده، تاریخ انتشار)

نکتهٔ سه‌زبانه:
برای هر متن، سه فیلد جداگانه ذخیره می‌شود: name_en / name_de / name_fa
و propertyای مثل `name` بر اساس زبان فعال فعلی، متن درست را برمی‌گرداند.
اگر متن آن زبان خالی بود، به انگلیسی برمی‌گردد (fallback).
"""
from django.conf import settings
from django.db import models
from django.utils import translation


class LocalizedMixin:
    """برگرداندن متن بر اساس زبان فعال: fa/de/en با fallback به en."""
    def _loc(self, field):
        lang = translation.get_language() or "en"
        if lang not in ("en", "de", "fa"):
            lang = "en"
        value = getattr(self, f"{field}_{lang}", "") or ""
        if not value and lang != "en":
            value = getattr(self, f"{field}_en", "") or ""
        return value


class BaseContent(models.Model):
    slug = models.SlugField(unique=True, max_length=120)
    image = models.CharField(
        max_length=255, blank=True,
        help_text="مسیر تصویر در static/img/ e.g. popular1.webp (یا آدرس کامل تصویر)",
    )
    is_published = models.BooleanField(default=True, verbose_name="منتشر شده؟")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ["order", "id"]

    def image_url(self):
        if not self.image:
            return ""
        if self.image.startswith(("http://", "https://")):
            return self.image
        from django.templatetags.static import static
        return static(f"img/{self.image.lstrip('/')}")


class Destination(BaseContent, LocalizedMixin):
    name_en = models.CharField(max_length=200)
    name_de = models.CharField(max_length=200, blank=True)
    name_fa = models.CharField(max_length=200, blank=True)
    country_en = models.CharField(max_length=120, blank=True)
    country_de = models.CharField(max_length=120, blank=True)
    country_fa = models.CharField(max_length=120, blank=True)
    description_en = models.TextField(blank=True)
    description_de = models.TextField(blank=True)
    description_fa = models.TextField(blank=True)

    class Meta(BaseContent.Meta):
        verbose_name = "مقصد"
        verbose_name_plural = "مقصدها"

    @property
    def name(self): return self._loc("name")
    @property
    def country(self): return self._loc("country")
    @property
    def description(self): return self._loc("description")
    def __str__(self): return self.name_en


class Hotel(BaseContent, LocalizedMixin):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="hotels", null=True, blank=True)
    name_en = models.CharField(max_length=200)
    name_de = models.CharField(max_length=200, blank=True)
    name_fa = models.CharField(max_length=200, blank=True)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0, help_text="از 0 تا 5")
    stars = models.PositiveSmallIntegerField(default=3)

    class Meta(BaseContent.Meta):
        verbose_name = "هتل"
        verbose_name_plural = "هتل‌ها"

    @property
    def name(self): return self._loc("name")
    def __str__(self): return self.name_en


class Activity(BaseContent, LocalizedMixin):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="activities", null=True, blank=True)
    title_en = models.CharField(max_length=200)
    title_de = models.CharField(max_length=200, blank=True)
    title_fa = models.CharField(max_length=200, blank=True)
    duration_minutes = models.PositiveIntegerField(default=60)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    class Meta(BaseContent.Meta):
        verbose_name = "فعالیت"
        verbose_name_plural = "فعالیت‌ها"

    @property
    def title(self): return self._loc("title") if hasattr(self, "_loc") else self.title_en
    # LocalizedMixin روی فیلد title کار می‌کند: title_en/title_de/title_fa
    def __str__(self): return self.title_en


class BlogPost(BaseContent, LocalizedMixin):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="blog_posts")
    title_en = models.CharField(max_length=250)
    title_de = models.CharField(max_length=250, blank=True)
    title_fa = models.CharField(max_length=250, blank=True)
    excerpt_en = models.TextField(blank=True)
    excerpt_de = models.TextField(blank=True)
    excerpt_fa = models.TextField(blank=True)
    body_en = models.TextField(blank=True)
    body_de = models.TextField(blank=True)
    body_fa = models.TextField(blank=True)
    published_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta(BaseContent.Meta):
        ordering = ["-published_at"]
        verbose_name = "نوشته وبلاگ"
        verbose_name_plural = "نوشته‌های وبلاگ"

    @property
    def title(self): return self._loc("title")
    @property
    def excerpt(self): return self._loc("excerpt")
    @property
    def body(self): return self._loc("body")
    def __str__(self): return self.title_en
