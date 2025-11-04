__all__ = ['FeedbackForm']

from django import forms

from .models import Feedback


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'mail', 'text']
        labels = {
            'name': 'Ваше имя',
            'mail': 'Ваша почта',
            'text': 'Что не так, брат?',
        }
        help_texts = {
            'text': 'Введите текст обращения',
        }
