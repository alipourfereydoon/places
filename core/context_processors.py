from django.utils import translation
def language_info(request):
    return {"current_language":translation.get_language() or "en","is_rtl":(translation.get_language() or "en").startswith("fa")}
