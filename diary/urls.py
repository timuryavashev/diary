from django.urls import path

from diary.views import (
    DiaryEntryCreateView,
    DiaryEntryDeleteView,
    DiaryEntryDetailView,
    DiaryEntryListView,
    DiaryEntryUpdateView,
    DiaryHome,
)

app_name = "diary"

urlpatterns = [
    path("diary/", DiaryEntryListView.as_view(), name="entries_list"),
    path("", DiaryHome.as_view(), name="home"),
    path("diary/<int:pk>/", DiaryEntryDetailView.as_view(), name="entry_detail"),
    path("diary/update/<int:pk>/", DiaryEntryUpdateView.as_view(), name="entry_update"),
    path("diary/create/", DiaryEntryCreateView.as_view(), name="entry_create"),
    path("diary/delete/<int:pk>/", DiaryEntryDeleteView.as_view(), name="entry_delete"),
]
