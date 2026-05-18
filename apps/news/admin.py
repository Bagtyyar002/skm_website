from django.contrib import admin
from django.utils.html import format_html
from .models import NewsCategory, News


@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    list_display = ('name_tk', 'name_ru', 'name_en', 'slug', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name_tk',)}


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'title_tk', 'category', 'published_at', 'is_published', 'views')
    list_editable = ('is_published',)
    list_filter = ('is_published', 'category', 'published_at')
    search_fields = ('title_tk', 'title_ru', 'title_en')
    date_hierarchy = 'published_at'
    readonly_fields = ('views', 'image_preview', 'created_at')

    fieldsets = (
        ('Sözbaşylar / Заголовки', {
            'fields': ('title_tk', 'title_ru', 'title_en'),
        }),
        ('Gysgaça / Краткое / Summary', {
            'fields': ('summary_tk', 'summary_ru', 'summary_en'),
        }),
        ('Surat / Фото / Image', {
            'fields': ('image', 'image_preview'),
        }),
        ('Mazmun (Türkmen)', {
            'fields': ('content_tk',),
            'classes': ('wide',),
        }),
        ('Содержание (Русский)', {
            'fields': ('content_ru',),
            'classes': ('wide',),
        }),
        ('Content (English)', {
            'fields': ('content_en',),
            'classes': ('wide',),
        }),
        ('Sazlamalar / Настройки', {
            'fields': ('category', 'published_at', 'is_published', 'views', 'created_at'),
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:80px;border-radius:4px;" />',
                obj.image.url
            )
        return '—'
    image_preview.short_description = 'Surat'
