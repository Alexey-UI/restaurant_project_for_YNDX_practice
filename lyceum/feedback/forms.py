__all__ = ['FeedbackForm']

from django import forms

from feedback.models import Feedback


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        exclude = ['created_on']
        fields = ['name', 'mail', 'text']
        labels = {
            'name': 'Ваше имя',
            'mail': 'Ваша почта',
            'text': 'Что не так, брат?',
        }
        help_texts = {
            'text': 'Введите текст обращения',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].required = False

        for field in self.visible_fields():
            widget = field.field.widget
            widget.attrs['class'] = 'form-control'
