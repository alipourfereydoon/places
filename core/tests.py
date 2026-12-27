
"""تست‌های بخش دوم و سوم‌زبانه: صفحه‌ها، RTL فارسی و مدل‌ها"""
from django.test import TestCase
from django.urls import reverse
from .models import Destination

class SmokeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        Destination.objects.create(slug="bali", name_en="Bali", name_de="Bali", name_fa="بالی", image="popular1.webp")
    def test_home_langs(self):
        for lang in ("en","de","fa"):
            r=self.client.get(f"/{lang}/"); self.assertEqual(r.status_code,200); self.assertContains(r,"destinations/bali/")
    def test_fa_rtl(self):
        self.assertContains(self.client.get("/fa/"), 'dir="rtl"')
    def test_destination_detail(self):
        self.assertEqual(self.client.get("/en/destinations/bali/").status_code,200)
    def test_set_language(self):
        r=self.client.post("/i18n/setlang/",{"language":"de","next":"/en/"}); self.assertEqual(r.status_code,302)
