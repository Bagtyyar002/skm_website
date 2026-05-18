SUPPORTED_LANGS = ['tk', 'ru', 'en']
DEFAULT_LANG = 'tk'


class LanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Check URL param ?lang=...
        if 'lang' in request.GET:
            lang = request.GET['lang']
            if lang in SUPPORTED_LANGS:
                request.session['lang'] = lang

        # Set lang on request object
        request.lang = request.session.get('lang', DEFAULT_LANG)

        response = self.get_response(request)
        return response
