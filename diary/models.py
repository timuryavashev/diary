from django.db import models

from users.models import CustomUser


class DiaryEntry(models.Model):

    title = models.CharField(max_length=150, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержание")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    entry_date = models.DateTimeField(verbose_name="Дата записи")

    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="diary_entries", verbose_name="Автор")

    class Meta:
        ordering = ["-entry_date", "-created_at"]
        verbose_name = "Запись в дневнике"
        verbose_name_plural = "Записи в дневнике"

    def __str__(self):
        return f"{self.entry_date}: {self.title}"
