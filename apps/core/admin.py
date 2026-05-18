from django.contrib import admin
from django.utils.html import format_html
from .models import SiteSettings, MenuItem, HeroBanner, Page


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('🖼 Logotip / Логотип / Logo', {
            'fields': ('logo', 'logo_preview'),
        }),
        ('🏫 Mekdep ady / Название / School name', {
            'fields': ('school_name_tk', 'school_name_ru', 'school_name_en'),
        }),
        ('📞 Habarlaşmak / Контакты / Contacts', {
            'fields': ('phone', 'email', 'website'),
        }),
        ('📍 Adres / Адрес / Address', {
            'fields': ('address_tk', 'address_ru', 'address_en'),
        }),
        ('🏷 Ýyl ady / Год / Year title', {
            'fields': ('year_title_tk', 'year_title_ru', 'year_title_en'),
        }),
        ('📝 Baş ýazgy / Шапка / Header about', {
            'fields': ('about_header_tk', 'about_header_ru', 'about_header_en'),
        }),
        ('📰 Habar lentasy / Бегущая строка / Ticker', {
            'fields': ('ticker_tk', 'ticker_ru', 'ticker_en'),
        }),
        ('🦶 Footer', {
            'fields': ('footer_text_tk', 'footer_text_ru', 'footer_text_en'),
        }),
        ('🌐 Sosial ulgamlar / Соцсети / Social', {
            'fields': ('facebook', 'instagram', 'youtube', 'telegram'),
            'classes': ('collapse',),
        }),
    )
    readonly_fields = ('logo_preview',)

    def logo_preview(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" style="max-height:100px;border-radius:8px;border:2px solid #1a5e2a;" />',
                obj.logo.url
            )
        return '(logotip ýok)'
    logo_preview.short_description = 'Häzirki logotip'

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


class SubMenuInline(admin.TabularInline):
    model = MenuItem
    fk_name = 'parent'
    extra = 1
    fields = ('name_tk', 'name_ru', 'name_en', 'url', 'order', 'is_active')
    verbose_name = 'Alt menýu / Подменю'
    verbose_name_plural = 'Alt menýular / Подменю'


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name_tk', 'name_ru', 'name_en', 'url', 'parent', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'parent')
    inlines = [SubMenuInline]

    def get_queryset(self, request):
        # Show only top-level items in main list
        return super().get_queryset(request).filter(parent=None)

    fieldsets = (
        ('Atlar / Названия / Names', {
            'fields': ('name_tk', 'name_ru', 'name_en'),
        }),
        ('Sazlamalar / Настройки / Settings', {
            'fields': ('url', 'parent', 'order', 'is_active', 'open_in_new_tab'),
        }),
    )


@admin.register(HeroBanner)
class HeroBannerAdmin(admin.ModelAdmin):
    list_display = ('title_tk', 'image_preview', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    readonly_fields = ('image_preview',)
    fieldsets = (
        ('Sözbaşylar / Заголовки / Titles', {
            'fields': ('title_tk', 'title_ru', 'title_en'),
        }),
        ('Kiçi sözbaşylar / Подзаголовки / Subtitles', {
            'fields': ('subtitle_tk', 'subtitle_ru', 'subtitle_en'),
            'classes': ('collapse',),
        }),
        ('Surat / Изображение / Image', {
            'fields': ('image', 'image_preview'),
        }),
        ('Sazlamalar / Настройки', {
            'fields': ('is_active', 'order'),
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:120px;border-radius:6px;" />',
                obj.image.url
            )
        return '(surat ýok)'
    image_preview.short_description = 'Görnüş'


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title_tk', 'slug', 'is_published', 'updated_at')
    list_editable = ('is_published',)
    prepopulated_fields = {'slug': ('title_tk',)}
    fieldsets = (
        ('Sözbaşylar / Заголовки / Titles', {
            'fields': ('slug', 'title_tk', 'title_ru', 'title_en', 'is_published'),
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
    )
