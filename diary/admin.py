from django.contrib import admin

from diary.models import DiaryEntry


@admin.register(DiaryEntry)
class CategoryAdmin(admin.ModelAdmin):
    pass
