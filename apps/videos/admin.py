from django.contrib import admin
from django.utils.html import format_html
from .models import Video


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('thumb_preview', 'title_tk', 'published_at', 'is_published',
                    'views', 'file_size')
    list_editable = ('is_published',)
    list_filter = ('is_published', 'published_at')
    search_fields = ('title_tk', 'title_ru', 'title_en')
    date_hierarchy = 'published_at'
    readonly_fields = ('views', 'thumb_preview', 'video_preview', 'file_size', 'created_at')

    fieldsets = (
        ('Atlar / Названия / Titles', {
            'fields': ('title_tk', 'title_ru', 'title_en'),
        }),
        ('Düşündiriş / Описание / Description', {
            'fields': ('description_tk', 'description_ru', 'description_en'),
            'classes': ('collapse',),
        }),
        ('📹 Wideo faýly / Файл видео', {
            'fields': ('file', 'video_preview', 'file_size'),
            'description': 'MP4, WebM ýa-da OGV formatda ýükläň. Maksimal ölçeg: server sazlamalaryna bagly.',
        }),
        ('🖼 Thumbnail', {
            'fields': ('thumbnail', 'thumb_preview'),
        }),
        ('Sazlamalar / Настройки', {
            'fields': ('published_at', 'is_published', 'views', 'created_at'),
        }),
    )

    def thumb_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" style="max-height:60px;border-radius:4px;" />',
                obj.thumbnail.url
            )
        if obj.file:
            return format_html(
                '<span style="background:#1a5e2a;color:#fff;padding:4px 10px;'
                'border-radius:4px;font-size:11px;">▶ Video</span>'
            )
        return '—'
    thumb_preview.short_description = 'Surat'

    def video_preview(self, obj):
        if obj.file:
            return format_html(
                '<video controls style="max-width:500px;max-height:280px;'
                'border-radius:8px;border:2px solid #1a5e2a;">'
                '<source src="{}" />'
                'Brauzer wideo goldamaýar.'
                '</video>',
                obj.file.url
            )
        return '(faýl ýok)'
    video_preview.short_description = 'Wideo görnüşi'

    def file_size(self, obj):
        return obj.file_size_display()
    file_size.short_description = 'Faýl ölçegi'
