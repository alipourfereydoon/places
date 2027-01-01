
"""تست‌های بخش دوم و سوم‌زبانه: صفحه‌ها، RTL فارسی و مدل‌ها"""
from django.test import TestCase
from django.urls import reverse
from .models import Destination, Hotel

class SmokeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        Destination.objects.create(slug="bali", name_en="Bali", name_de="Bali", name_fa="بالی", image="popular1.webp", country_en="Indonesia")
        from .models import Hotel
        Hotel.objects.create(slug="bali-hotel", name_en="Bali Hotel", destination=Destination.objects.first(), price_per_night=100, rating="4.5", stars=4, image="hotel1.webp")
    def test_home_langs(self):
        for lang in ("en","de","fa"):
            r=self.client.get(f"/{lang}/"); self.assertEqual(r.status_code,200); self.assertContains(r,"destinations/bali/")
    def test_fa_rtl(self):
        self.assertContains(self.client.get("/fa/"), 'dir="rtl"')
    def test_destination_detail(self):
        self.assertEqual(self.client.get("/en/destinations/bali/").status_code,200)
    def test_set_language(self):
        r=self.client.post("/i18n/setlang/",{"language":"de","next":"/en/"}); self.assertEqual(r.status_code,302)

class SearchAuthTests(TestCase):
    def setUp(self):
        Destination.objects.create(slug="bali", name_en="Bali", name_fa="بالی", country_en="Indonesia", image="popular1.webp")
    def test_search_destination(self):
        self.assertContains(self.client.get("/en/destinations/?q=bal"), "Bali")
        self.assertContains(self.client.get("/en/destinations/?q=xyz-no-match"), "No items")
    def test_hotel_filter(self):
        d=Destination.objects.first(); Hotel.objects.create(slug="h1",name_en="Cheap",destination=d,price_per_night=50,rating="3.0",stars=2)
        Hotel.objects.create(slug="h2",name_en="Lux",destination=d,price_per_night=500,rating="5.0",stars=5)
        r=self.client.get("/en/hotels/?max_price=100"); self.assertContains(r,"Cheap"); self.assertNotContains(r,"Lux")
    def test_signup_and_login_pages(self):
        self.assertEqual(self.client.get("/en/accounts/signup/").status_code,200)
        self.assertEqual(self.client.get("/en/accounts/login/").status_code,200)
        r=self.client.post("/en/accounts/signup/",{"username":"newuser","password1":"TestPass12345!","password2":"TestPass12345!"}); self.assertEqual(r.status_code,302)
    def test_home_images_responsive(self):
        r=self.client.get("/en/"); self.assertContains(r,"popular-card"); self.assertContains(r,'width="360"')
        self.assertContains(r,"responsive.css")
