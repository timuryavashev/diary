from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.utils import timezone

from diary.forms import DiaryEntryForm
from diary.models import DiaryEntry
from diary.services import get_entries_stats


class DiaryEntryListView(LoginRequiredMixin, ListView):
    model = DiaryEntry
    context_object_name = 'diary_entries'
    template_name = 'diary/entries_list.html'
    
    def get_queryset(self):
        queryset = DiaryEntry.objects.filter(owner=self.request.user)
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query)
            )
        return queryset


class DiaryHome(ListView):

    model = DiaryEntry
    context_object_name = 'diary_entries'
    template_name = 'diary/home.html'

    def get_queryset(self):
        today = timezone.now().date()
        queryset = DiaryEntry.objects.filter(
            owner=self.request.user,
            entry_date__date=today
        )
        return queryset

    def get_context_data(self, *, object_list=None, **kwargs):
        context_data = super().get_context_data(**kwargs)
        stats = get_entries_stats(self.request.user)
        context_data.update(stats)
        return context_data


class DiaryEntryDetailView(DetailView):
    model = DiaryEntry
    template_name = 'diary/entry_detail.html'
    context_object_name = 'diary_entry'


class DiaryEntryCreateView(LoginRequiredMixin, CreateView):

    model = DiaryEntry
    template_name = 'diary/entry_form.html'
    form_class = DiaryEntryForm

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("diary:entry_detail", args=[self.object.pk])


class DiaryEntryUpdateView(LoginRequiredMixin, UpdateView):

    model = DiaryEntry
    form_class = DiaryEntryForm
    template_name = 'diary/entry_form.html'

    def get_success_url(self):
        return reverse("diary:entry_detail", args=[self.object.pk])


class DiaryEntryDeleteView(LoginRequiredMixin, DeleteView):
    model = DiaryEntry
    success_url = reverse_lazy('diary:entries_list')
