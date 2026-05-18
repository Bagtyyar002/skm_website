from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField


class SiteSettings(models.Model):
    """Singleton: website-wide settings editable from admin."""
    # Identity
    logo = models.ImageField(upload_to='logo/', blank=True, null=True,
                             verbose_name='Logotip / Логотип / Logo')
    school_name_tk = models.CharField(max_length=300, verbose_name='Mekdep ady (TM)',
                                      default='Okuw Mekdebi')
    school_name_ru = models.CharField(max_length=300, verbose_name='Название (RU)',
                                      default='Учебное заведение')
    school_name_en = models.CharField(max_length=300, verbose_name='School name (EN)',
                                      default='Educational Institution')
    # Contacts
    phone = models.CharField(max_length=50, blank=True, verbose_name='Telefon / Телефон')
    email = models.EmailField(blank=True, verbose_name='Email')
    website = models.URLField(blank=True, verbose_name='Website URL')
    # Address (3 langs)
    address_tk = models.CharField(max_length=300, blank=True, verbose_name='Adres (TM)')
    address_ru = models.CharField(max_length=300, blank=True, verbose_name='Адрес (RU)')
    address_en = models.CharField(max_length=300, blank=True, verbose_name='Address (EN)')
    # Year/slogan in header (3 langs)
    year_title_tk = models.CharField(max_length=200, blank=True,
                                     verbose_name='Ýyl ady (TM)',
                                     default='Halkara parahatçylyk we ynanyşmak ýyly')
    year_title_ru = models.CharField(max_length=200, blank=True,
                                     verbose_name='Год (RU)',
                                     default='Год международного мира и доверия')
    year_title_en = models.CharField(max_length=200, blank=True,
                                     verbose_name='Year title (EN)',
                                     default='Year of International Peace and Trust')
    # About header tagline (3 langs)
    about_header_tk = models.TextField(blank=True, verbose_name='Baş söz (TM)')
    about_header_ru = models.TextField(blank=True, verbose_name='Заголовок (RU)')
    about_header_en = models.TextField(blank=True, verbose_name='Header text (EN)')
    # Footer (3 langs)
    footer_text_tk = models.TextField(blank=True, verbose_name='Footer (TM)')
    footer_text_ru = models.TextField(blank=True, verbose_name='Footer (RU)')
    footer_text_en = models.TextField(blank=True, verbose_name='Footer (EN)')
    # Ticker/marquee text
    ticker_tk = models.TextField(blank=True, verbose_name='Habar lentasy (TM)')
    ticker_ru = models.TextField(blank=True, verbose_name='Бегущая строка (RU)')
    ticker_en = models.TextField(blank=True, verbose_name='Ticker text (EN)')
    # Social links
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    telegram = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Sayt sazlamalary / Настройки сайта'
        verbose_name_plural = 'Sayt sazlamalary / Настройки сайта'

    def __str__(self):
        return 'Sayt Sazlamalary'

    def save(self, *args, **kwargs):
        # Enforce singleton
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def get_field(self, field, lang):
        return getattr(self, f'{field}_{lang}', '') or getattr(self, f'{field}_tk', '')


class MenuItem(models.Model):
    name_tk = models.CharField(max_length=100, verbose_name='Ady (TM)')
    name_ru = models.CharField(max_length=100, verbose_name='Название (RU)')
    name_en = models.CharField(max_length=100, verbose_name='Name (EN)')
    url = models.CharField(max_length=300, blank=True,
                           help_text='URL or named URL, e.g. /news/ or news:list',
                           verbose_name='URL')
    parent = models.ForeignKey('self', null=True, blank=True,
                               on_delete=models.CASCADE,
                               related_name='children',
                               verbose_name='Ene menýu / Родительский пункт')
    order = models.PositiveIntegerField(default=0, verbose_name='Tertip / Порядок')
    is_active = models.BooleanField(default=True, verbose_name='Aktiwmi? / Активен?')
    open_in_new_tab = models.BooleanField(default=False, verbose_name='Täze goýnukda / В новой вкладке')

    class Meta:
        verbose_name = 'Menýu elementi / Пункт меню'
        verbose_name_plural = 'Menýu / Меню'
        ordering = ['order']

    def __str__(self):
        return self.name_tk or self.name_ru or self.name_en

    def get_name(self, lang='tk'):
        return getattr(self, f'name_{lang}', '') or self.name_tk


class HeroBanner(models.Model):
    title_tk = models.CharField(max_length=300, verbose_name='Sözbaşy (TM)')
    title_ru = models.CharField(max_length=300, verbose_name='Заголовок (RU)')
    title_en = models.CharField(max_length=300, verbose_name='Title (EN)')
    subtitle_tk = models.TextField(blank=True, verbose_name='Kiçi sözbaşy (TM)')
    subtitle_ru = models.TextField(blank=True, verbose_name='Подзаголовок (RU)')
    subtitle_en = models.TextField(blank=True, verbose_name='Subtitle (EN)')
    image = models.ImageField(upload_to='banners/', blank=True, null=True,
                              verbose_name='Surat / Изображение')
    is_active = models.BooleanField(default=True, verbose_name='Aktiwmi?')
    order = models.PositiveIntegerField(default=0, verbose_name='Tertip')

    class Meta:
        verbose_name = 'Baş banner / Баннер'
        verbose_name_plural = 'Baş bannerler / Баннеры'
        ordering = ['order']

    def __str__(self):
        return self.title_tk or self.title_ru

    def get_field(self, field, lang):
        return getattr(self, f'{field}_{lang}', '') or getattr(self, f'{field}_tk', '')


class Page(models.Model):
    slug = models.SlugField(unique=True, verbose_name='Slug (URL)')
    title_tk = models.CharField(max_length=300, verbose_name='Sözbaşy (TM)')
    title_ru = models.CharField(max_length=300, verbose_name='Заголовок (RU)')
    title_en = models.CharField(max_length=300, verbose_name='Title (EN)')
    content_tk = RichTextUploadingField(verbose_name='Mazmun (TM)')
    content_ru = RichTextUploadingField(verbose_name='Содержание (RU)')
    content_en = RichTextUploadingField(verbose_name='Content (EN)')
    is_published = models.BooleanField(default=True, verbose_name='Çap edildi?')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Sahypa / Страница'
        verbose_name_plural = 'Sahypalar / Страницы'

    def __str__(self):
        return self.title_tk or self.slug

    def get_field(self, field, lang):
        return getattr(self, f'{field}_{lang}', '') or getattr(self, f'{field}_tk', '')
