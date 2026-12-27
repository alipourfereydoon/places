
"""
بخش دوم — ویوها (Views)
داده‌ها دیگر ثابت نیستند؛ از دیتابیس خوانده می‌شوند:
- صفحهٔ اصلی: مقصدها، هتل‌ها، فعالیت‌ها و آخرین نوشته‌های وبلاگ
- هر بخش صفحهٔ جزئیات خودش را دارد: /destinations/<slug>/ و ...
"""
from django.shortcuts import get_object_or_404, render
from .models import Activity, BlogPost, Destination, Hotel


def _published(qs):
    return qs.filter(is_published=True)


def home(request):
    context = {
        "destinations": _published(Destination.objects.prefetch_related("hotels", "activities")),
        "hotels": _published(Hotel.objects.select_related("destination")),
        "activities": _published(Activity.objects.select_related("destination")),
        "blog_posts": _published(BlogPost.objects.select_related("author"))[:2],
    }
    return render(request, "home.html", context)


def destination_list(request):
    return render(request, "list.html", {"items": _published(Destination.objects.all()), "kind": "destination"})


def destination_detail(request, slug):
    obj = get_object_or_404(Destination, slug=slug, is_published=True)
    return render(request, "detail.html", {"obj": obj, "kind": "destination",
        "hotels": obj.hotels.filter(is_published=True), "activities": obj.activities.filter(is_published=True)})


def hotel_detail(request, slug):
    obj = get_object_or_404(Hotel, slug=slug, is_published=True)
    return render(request, "detail.html", {"obj": obj, "kind": "hotel"})


def activity_detail(request, slug):
    obj = get_object_or_404(Activity, slug=slug, is_published=True)
    return render(request, "detail.html", {"obj": obj, "kind": "activity"})


def blog_list(request):
    return render(request, "list.html", {"items": _published(BlogPost.objects.all()), "kind": "blog"})


def blog_detail(request, slug):
    obj = get_object_or_404(BlogPost, slug=slug, is_published=True)
    return render(request, "detail.html", {"obj": obj, "kind": "blog"})
