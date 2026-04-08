from django.views.generic import ListView

from diary.models import DiaryEntry


class DiaryEntryListView(ListView):
    model = DiaryEntry
    context_object_name = 'diary_entries'
    template_name = 'diary/entries_list.html'
