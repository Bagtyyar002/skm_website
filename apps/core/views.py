from django.shortcuts import render, get_object_or_404
from apps.news.models import News
from apps.videos.models import Video
from .models import Page


def index(request):
    lang = request.lang
    news = News.objects.filter(is_published=True).order_by('-published_at')[:6]
    videos = Video.objects.filter(is_published=True).order_by('-published_at')[:4]

    def tr(obj, field):
        return getattr(obj, f'{field}_{lang}', '') or getattr(obj, f'{field}_tk', '')

    news_data = [
        {
            'obj': n,
            'title': tr(n, 'title'),
            'summary': tr(n, 'summary'),
            'category': tr(n.category, 'name') if n.category else '',
        }
        for n in news
    ]
    video_data = [
        {
            'obj': v,
            'title': tr(v, 'title'),
            'description': tr(v, 'description'),
        }
        for v in videos
    ]

    return render(request, 'index.html', {
        'news_list': news_data,
        'video_list': video_data,
    })


def page_detail(request, slug):
    page = get_object_or_404(Page, slug=slug, is_published=True)
    lang = request.lang
    title = getattr(page, f'title_{lang}', '') or page.title_tk
    content = getattr(page, f'content_{lang}', '') or page.content_tk
    return render(request, 'page_detail.html', {
        'page': page,
        'title': title,
        'content': content,
    })


def set_language(request):
    from django.http import HttpResponseRedirect
    lang = request.GET.get('lang', 'tk')
    if lang in ['tk', 'ru', 'en']:
        request.session['lang'] = lang
    next_url = request.META.get('HTTP_REFERER', '/')
    return HttpResponseRedirect(next_url)
