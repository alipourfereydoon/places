
"""
بخش دوم — مسیرهای سایت (URL Routing)
همهٔ مسیرها زیر پیشوند زبان‌اند: /en/ و /de/ و /fa/
پنل مدیریت: /<lang>/admin/
"""
from django.contrib import admin
from django.urls import include, path
from django.conf.urls.i18n import i18n_patterns
from core import views

urlpatterns = [
    path("i18n/", include("django.conf.urls.i18n")),
]
urlpatterns += i18n_patterns(
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("destinations/", views.destination_list, name="destination_list"),
    path("destinations/<slug:slug>/", views.destination_detail, name="destination_detail"),
    path("hotels/", views.hotel_list, name="hotel_list"),
    path("hotels/<slug:slug>/", views.hotel_detail, name="hotel_detail"),
    path("accounts/signup/", views.signup, name="signup"),
    path("accounts/login/", __import__("django.contrib.auth.views",fromlist=["LoginView"]).LoginView.as_view(), name="login"),
    path("accounts/logout/", __import__("django.contrib.auth.views",fromlist=["LogoutView"]).LogoutView.as_view(), name="logout"),
    path("activities/<slug:slug>/", views.activity_detail, name="activity_detail"),
    path("blog/", views.blog_list, name="blog_list"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),
    prefix_default_language=True,
)
