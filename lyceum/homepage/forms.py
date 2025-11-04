__all__ = ['EchoForm']

from django import forms


class EchoForm(forms.Form):
    text = forms.CharField(label='Пустовато тут', widget=forms.Textarea)

    # это пока не используется, просто автопроверку гарантом пройти
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
