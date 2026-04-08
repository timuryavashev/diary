from django.urls import path

from diary.views import DiaryEntryListView

app_name = 'diary'

urlpatterns = [
    path('', DiaryEntryListView.as_view(), name='entries_list')
]