
"""
بخش دوم — ویوها (Views)
داده‌ها دیگر ثابت نیستند؛ از دیتابیس خوانده می‌شوند:
- صفحهٔ اصلی: مقصدها، هتل‌ها، فعالیت‌ها و آخرین نوشته‌های وبلاگ
- هر بخش صفحهٔ جزئیات خودش را دارد: /destinations/<slug>/ و ...
"""
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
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

def _text_q(qs, q, fields):
    if q:
        cond=Q()
        for f in fields: cond |= Q(**{f+"__icontains": q})
        qs=qs.filter(cond)
    return qs

def destination_list(request):
    qs=_published(Destination.objects.all())
    q=request.GET.get("q","").strip(); country=request.GET.get("country","").strip()
    act=request.GET.get("activity","").strip()
    qs=_text_q(qs,q,["name_en","name_de","name_fa","country_en","country_de","country_fa"])
    if country: qs=qs.filter(country_en__icontains=country)|qs.filter(country_de__icontains=country)|qs.filter(country_fa__icontains=country)
    if act: qs=qs.filter(activities__is_published=True).filter(Q(activities__title_en__icontains=act)|Q(activities__title_de__icontains=act)|Q(activities__title_fa__icontains=act)).distinct()
    return render(request,"list.html",{"items":qs,"kind":"destination","filters":{"q":q,"country":country}})

def hotel_list(request):
    qs=_published(Hotel.objects.select_related("destination"))
    f={k:request.GET.get(k,"").strip() for k in ("q","destination","max_price","min_rating","stars")}
    qs=_text_q(qs,f["q"],["name_en","name_de","name_fa"])
    if f["destination"]: qs=qs.filter(destination__slug=f["destination"])
    if f["max_price"]: qs=qs.filter(price_per_night__lte=f["max_price"])
    if f["min_rating"]: qs=qs.filter(rating__gte=f["min_rating"])
    if f["stars"]: qs=qs.filter(stars=f["stars"])
    return render(request,"list.html",{"items":qs,"kind":"hotel","filters":f,"destinations":_published(Destination.objects.all())})

def signup(request):
    form=UserCreationForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        user=form.save(); login(request,user); messages.success(request,_("Account created. Welcome!"))
        return redirect("home")
    return render(request,"registration/signup.html",{"form":form})
