from datetime import timedelta

from django.utils import timezone

from diary.models import DiaryEntry


def get_entries_stats(user):

    now = timezone.now()

    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    week_start = now - timedelta(days=7)
    queryset = DiaryEntry.objects.filter(owner=user)

    return {
        "all_entries": queryset.count(),
        "month_entries": queryset.filter(created_at__gte=month_start).count(),
        "week_entries": queryset.filter(created_at__gte=week_start).count(),
    }
