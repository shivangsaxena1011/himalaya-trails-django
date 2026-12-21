from .models import Destination, SiteSettings


def site_context(request):
    return {
        "site_settings": SiteSettings.get_solo(),
        "nav_destinations": Destination.objects.filter(is_featured=True)[:6],
    }
