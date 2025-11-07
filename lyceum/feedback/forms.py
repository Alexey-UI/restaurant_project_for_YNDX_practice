__all__ = ['AuthorForm', 'FeedbackForm', 'FilesForm']

from django import forms

from feedback.models import Feedback, FeedbackPersonalData


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultiFileField(forms.FileField):
    def clean(self, data, initial=None):
        if not data:
            return []

        if not isinstance(data, (list, tuple)):
            data = [data]

        cleaned_files = []
        for f in data:
            cleaned_files.append(super().clean(f, initial))

        return cleaned_files


class AuthorForm(forms.ModelForm):
    class Meta:
        model = FeedbackPersonalData
        fields = ['name', 'mail']
        labels = {
            'name': 'Имя',
            'mail': 'Почта',
        }
        help_texts = {
            'mail': 'Введите корректный адрес электронной почты',
        }

    def clean_mail(self):
        mail = self.cleaned_data.get('mail')
        if mail:
            return mail.strip()

        return mail


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        exclude = ['status', 'personal_data', 'created_on']
        labels = {
            'text': 'Что не так, брат?',
        }
        help_texts = {
            'text': 'Введите текст обращения',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs['class'] = 'form-control'


class FilesForm(forms.Form):
    files = MultiFileField(
        widget=MultipleFileInput(attrs={'multiple': True}),
        required=False,
        label='Прикрепите файлы, если надо',
        help_text='Можно прикрепить несколько файлов',
    )
