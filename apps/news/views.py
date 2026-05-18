from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import News, NewsCategory


def news_list(request):
    lang = request.lang
    category_slug = request.GET.get('category')
    qs = News.objects.filter(is_published=True).order_by('-published_at')

    active_cat = None
    if category_slug:
        active_cat = get_object_or_404(NewsCategory, slug=category_slug)
        qs = qs.filter(category=active_cat)

    paginator = Paginator(qs, 9)
    page_num = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_num)

    categories = NewsCategory.objects.all()
    cat_data = [{'obj': c, 'name': c.get_name(lang)} for c in categories]

    news_data = []
    for n in page_obj:
        news_data.append({
            'obj': n,
            'title': n.get_field('title', lang),
            'summary': n.get_field('summary', lang),
            'category': n.category.get_name(lang) if n.category else '',
        })

    return render(request, 'news/list.html', {
        'news_data': news_data,
        'page_obj': page_obj,
        'categories': cat_data,
        'active_cat': active_cat,
    })


def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk, is_published=True)
    lang = request.lang

    # Increment views
    News.objects.filter(pk=pk).update(views=news.views + 1)

    # Related news
    related = News.objects.filter(
        is_published=True, category=news.category
    ).exclude(pk=pk).order_by('-published_at')[:3]

    related_data = [
        {
            'obj': r,
            'title': r.get_field('title', lang),
            'summary': r.get_field('summary', lang),
        }
        for r in related
    ]

    return render(request, 'news/detail.html', {
        'news': news,
        'title': news.get_field('title', lang),
        'content': news.get_field('content', lang),
        'category': news.category.get_name(lang) if news.category else '',
        'related': related_data,
    })
