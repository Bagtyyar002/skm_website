from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField


class NewsCategory(models.Model):
    name_tk = models.CharField(max_length=100, verbose_name='Ady (TM)')
    name_ru = models.CharField(max_length=100, verbose_name='Название (RU)')
    name_en = models.CharField(max_length=100, verbose_name='Name (EN)')
    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = 'Habar kategoriýasy / Категория'
        verbose_name_plural = 'Habar kategoriýalary / Категории'
        ordering = ['order']

    def __str__(self):
        return self.name_tk or self.name_ru

    def get_name(self, lang='tk'):
        return getattr(self, f'name_{lang}', '') or self.name_tk


class News(models.Model):
    title_tk = models.CharField(max_length=400, verbose_name='Sözbaşy (TM)')
    title_ru = models.CharField(max_length=400, verbose_name='Заголовок (RU)')
    title_en = models.CharField(max_length=400, verbose_name='Title (EN)')
    summary_tk = models.TextField(blank=True, verbose_name='Gysgaça (TM)')
    summary_ru = models.TextField(blank=True, verbose_name='Краткое описание (RU)')
    summary_en = models.TextField(blank=True, verbose_name='Summary (EN)')
    content_tk = RichTextUploadingField(verbose_name='Mazmun (TM)')
    content_ru = RichTextUploadingField(verbose_name='Содержание (RU)')
    content_en = RichTextUploadingField(verbose_name='Content (EN)')
    image = models.ImageField(upload_to='news/%Y/%m/', blank=True, null=True,
                              verbose_name='Surat / Фото')
    category = models.ForeignKey(NewsCategory, on_delete=models.SET_NULL,
                                 null=True, blank=True,
                                 related_name='news',
                                 verbose_name='Kategoriýa / Категория')
    published_at = models.DateTimeField(verbose_name='Çap senesi / Дата публикации')
    is_published = models.BooleanField(default=True, verbose_name='Çap edildi?')
    views = models.PositiveIntegerField(default=0, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Habar / Новость'
        verbose_name_plural = 'Habarlar / Новости'
        ordering = ['-published_at']

    def __str__(self):
        return self.title_tk or self.title_ru

    def get_field(self, field, lang):
        return getattr(self, f'{field}_{lang}', '') or getattr(self, f'{field}_tk', '')
