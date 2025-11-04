__all__ = ['EchoForm']

from django import forms


class EchoForm(forms.Form):
    text = forms.CharField(label='Пустовато тут', widget=forms.Textarea)
