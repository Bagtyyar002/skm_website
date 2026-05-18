from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Video


def video_list(request):
    lang = request.lang
    qs = Video.objects.filter(is_published=True).order_by('-published_at')
    paginator = Paginator(qs, 8)
    page_obj = paginator.get_page(request.GET.get('page', 1))

    video_data = [
        {
            'obj': v,
            'title': v.get_field('title', lang),
            'description': v.get_field('description', lang),
        }
        for v in page_obj
    ]

    return render(request, 'videos/list.html', {
        'video_data': video_data,
        'page_obj': page_obj,
    })


def video_detail(request, pk):
    video = get_object_or_404(Video, pk=pk, is_published=True)
    lang = request.lang
    Video.objects.filter(pk=pk).update(views=video.views + 1)

    related = Video.objects.filter(is_published=True).exclude(pk=pk).order_by('-published_at')[:4]
    related_data = [
        {'obj': r, 'title': r.get_field('title', lang)}
        for r in related
    ]

    return render(request, 'videos/detail.html', {
        'video': video,
        'title': video.get_field('title', lang),
        'description': video.get_field('description', lang),
        'related': related_data,
    })
