from django.shortcuts import render
from django.utils.translation import gettext as _
def home(request):
    context={"popular_places":[_("Bali"),_("Borobudur"),_("Kuta Beach"),_("Bromo"),_("Uluwatu")],"hotels":[_("Hotel 1"),_("Hotel 2"),_("Hotel 3"),_("Hotel 4")]}
    return render(request,"home.html",context)
