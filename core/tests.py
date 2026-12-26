from django.test import TestCase
from django.urls import reverse
class SmokeTests(TestCase):
    def test_home_en(self): self.assertEqual(self.client.get("/en/").status_code,200)
    def test_home_de(self): self.assertEqual(self.client.get("/de/").status_code,200)
    def test_home_fa(self):
        r=self.client.get("/fa/"); self.assertEqual(r.status_code,200); self.assertContains(r,b'dir="rtl"')
    def test_set_language(self):
        r=self.client.post("/i18n/setlang/",{"language":"de","next":"/de/"}); self.assertEqual(r.status_code,302)
