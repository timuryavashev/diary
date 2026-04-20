from django import forms

from diary.models import DiaryEntry


class DiaryEntryForm(forms.ModelForm):
    class Meta:
        model = DiaryEntry
        fields = [
            "title",
            "content",
            "entry_date",
        ]
        widgets = {
            "entry_date": forms.DateInput(
                attrs={
                    "type": "datetime-local",
                    "class": "form-control",
                }
            ),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "content": forms.Textarea(attrs={"class": "form-control"}),
        }
