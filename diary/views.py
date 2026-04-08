from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy

from diary.forms import DiaryEntryForm
from diary.models import DiaryEntry


class DiaryEntryListView(ListView):
    model = DiaryEntry
    context_object_name = 'diary_entries'
    template_name = 'diary/entries_list.html'


class DiaryHome(ListView):

    model = DiaryEntry
    context_object_name = 'diary_entries'
    template_name = 'diary/home.html'


class DiaryEntryDetailView(DetailView):
    model = DiaryEntry
    template_name = 'diary/entry_detail.html'
    context_object_name = 'diary_entry'


class DiaryEntryCreateView(CreateView):

    model = DiaryEntry
    template_name = 'diary/entry_form.html'
    form_class = DiaryEntryForm

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("diary:entry_detail", args=[self.object.pk])


class DiaryEntryUpdateView(UpdateView):

    model = DiaryEntry
    form_class = DiaryEntryForm
    template_name = 'diary/entry_form.html'

    def get_success_url(self):
        return reverse("diary:entry_detail", args=[self.object.pk])


class DiaryEntryDeleteView(DeleteView):
    model = DiaryEntry
    success_url = reverse_lazy('diary:entries_list')
