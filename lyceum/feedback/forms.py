__all__ = ['FeedbackForm']

from django import forms

from feedback.models import Feedback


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
            cleaned_files.append(forms.FileField.clean(self, f, initial))

        return cleaned_files


class FeedbackForm(forms.ModelForm):
    name = forms.CharField(label='имя', required=False)
    mail = forms.EmailField(label='почта')
    files = MultiFileField(
        widget=MultipleFileInput(attrs={'multiple': True}),
        required=False,
        label='Прикрепите файлы, если надо',
        help_text='Допустимо прикрепить несколько файлов',
    )

    class Meta:
        model = Feedback
        fields = ['text']
        labels = {
            'text': 'Что не так, брат?',
        }
        help_texts = {
            'text': 'Введите текст обращения',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].required = False

        for field in self.visible_fields():
            field.field.widget.attrs['class'] = 'form-control'

    # def save(self, commit=True):
    #     name = self.cleaned_data.get('name')
    #     mail = self.cleaned_data.get('mail')
    #     text = self.cleaned_data.get('text')

    #     personal_data, _ = FeedbackPersonalData.objects.get_or_create(
    #         mail=mail,
    #         defaults={'name': name},
    #     )

    #     feedback = Feedback.objects.create(
    #         text=text,
    #         personal_data=personal_data,
    #     )

    #     return feedback

    def clean_mail(self):
        mail = self.cleaned_data.get('mail')
        if mail:
            return mail.strip().lower()

        return mail
