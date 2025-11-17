from django import forms

POSSIBLE_RATINGS = [(i, str(i)) for i in range(1, 6)]


class RatingForm(forms.Form):
    value = forms.ChoiceField(
        choices=POSSIBLE_RATINGS,
        label='ваша оценка',
        required=True,
    )
