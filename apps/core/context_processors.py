from .models import SiteSettings, MenuItem, HeroBanner


def site_context(request):
    lang = getattr(request, 'lang', 'tk')
    settings = SiteSettings.get()

    def tr(obj, field):
        """Get translated field from object."""
        return getattr(obj, f'{field}_{lang}', '') or getattr(obj, f'{field}_tk', '')

    # Build resolved site dict
    site = {
        'logo': settings.logo,
        'phone': settings.phone,
        'email': settings.email,
        'website': settings.website,
        'name': tr(settings, 'school_name'),
        'year_title': tr(settings, 'year_title'),
        'about_header': tr(settings, 'about_header'),
        'address': tr(settings, 'address'),
        'footer_text': tr(settings, 'footer_text'),
        'ticker': tr(settings, 'ticker'),
        'facebook': settings.facebook,
        'instagram': settings.instagram,
        'youtube': settings.youtube,
        'telegram': settings.telegram,
    }

    # Menu: top-level items with their children
    top_menu = MenuItem.objects.filter(parent=None, is_active=True).prefetch_related('children')
    menu_items = []
    for item in top_menu:
        children = [c for c in item.children.filter(is_active=True)]
        menu_items.append({
            'name': tr(item, 'name'),
            'url': item.url or '#',
            'new_tab': item.open_in_new_tab,
            'children': [
                {
                    'name': tr(c, 'name'),
                    'url': c.url or '#',
                    'new_tab': c.open_in_new_tab,
                }
                for c in children
            ],
        })

    # Active banner
    banners = HeroBanner.objects.filter(is_active=True).order_by('order')
    active_banner = None
    if banners.exists():
        b = banners.first()
        active_banner = {
            'title': tr(b, 'title'),
            'subtitle': tr(b, 'subtitle'),
            'image': b.image,
        }

    return {
        'lang': lang,
        'site': site,
        'menu_items': menu_items,
        'active_banner': active_banner,
        'LANGUAGES': [
            ('tk', 'TM'),
            ('ru', 'RU'),
            ('en', 'EN'),
        ],
    }
