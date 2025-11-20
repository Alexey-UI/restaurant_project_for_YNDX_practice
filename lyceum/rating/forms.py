from django import forms

from rating.models import Rating


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['value']
        widgets = {
            'value': forms.RadioSelect(choices=Rating.RatingValue.choices),
        }
        labels = {
            'value': 'Ваша оценка',
        }
