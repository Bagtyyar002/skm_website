from django.db import models


def video_upload_path(instance, filename):
    return f'videos/{filename}'


def thumb_upload_path(instance, filename):
    return f'video_thumbs/{filename}'


class Video(models.Model):
    title_tk = models.CharField(max_length=400, verbose_name='Ady (TM)')
    title_ru = models.CharField(max_length=400, verbose_name='Название (RU)')
    title_en = models.CharField(max_length=400, verbose_name='Title (EN)')
    description_tk = models.TextField(blank=True, verbose_name='Düşündiriş (TM)')
    description_ru = models.TextField(blank=True, verbose_name='Описание (RU)')
    description_en = models.TextField(blank=True, verbose_name='Description (EN)')
    file = models.FileField(upload_to=video_upload_path,
                            verbose_name='Wideo faýly / Файл видео',
                            help_text='MP4, WebM, OGV format kabul edilýär')
    thumbnail = models.ImageField(upload_to=thumb_upload_path, blank=True, null=True,
                                  verbose_name='Surat (thumbnail)')
    published_at = models.DateTimeField(verbose_name='Çap senesi')
    is_published = models.BooleanField(default=True, verbose_name='Çap edildi?')
    views = models.PositiveIntegerField(default=0, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Wideo / Видео'
        verbose_name_plural = 'Wideolar / Видео'
        ordering = ['-published_at']

    def __str__(self):
        return self.title_tk or self.title_ru

    def get_field(self, field, lang):
        return getattr(self, f'{field}_{lang}', '') or getattr(self, f'{field}_tk', '')

    def file_size_display(self):
        try:
            size = self.file.size
            if size < 1024 * 1024:
                return f'{size / 1024:.1f} KB'
            elif size < 1024 * 1024 * 1024:
                return f'{size / 1024 / 1024:.1f} MB'
            return f'{size / 1024 / 1024 / 1024:.1f} GB'
        except Exception:
            return '—'
    file_size_display.short_description = 'Faýl ölçegi / Размер файла'
