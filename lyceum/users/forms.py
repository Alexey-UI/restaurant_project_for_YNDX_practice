__all__ = ()


from django import forms
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from users.models import Profile

User = get_user_model()


class SignUpForm(forms.ModelForm):
    email = forms.EmailField(label='Почта', required=True)
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    password2 = forms.CharField(
        label='Повторите пароль',
        widget=forms.PasswordInput,
    )

    class Meta:
        model = User
        fields = ('username', 'email')

    def clean_password2(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Пароли не совпадают, лох получается')

        return p2

    def save(self, commit=True, is_active=False):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.is_active = is_active
        if commit:
            user.save()

        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            Profile.birthday.field.name,
            Profile.image.field.name,
            Profile.coffee_count.field.name,
        ]
        labels = {
            Profile.birthday.field.name: 'Дата рождения',
            Profile.image.field.name: 'Аватарка',
            Profile.coffee_count.field.name: 'Счетчик кофе',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'coffee_count' in self.fields:
            self.fields['coffee_count'].disabled = True
            self.fields['coffee_count'].required = False

    def save(self, commit=True):
        obj = super().save(commit=False)
        if getattr(self, 'instance', None) and getattr(
            self.instance,
            'pk',
            None,
        ):
            obj.coffee_count = self.instance.coffee_count

        if commit:
            obj.save()

        return obj


class EmailOrUsernameAuthenticationForm(forms.Form):
    login = forms.CharField(label='логин или почта')
    password = forms.CharField(widget=forms.PasswordInput, label='пароль')

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        login = cleaned_data.get('login')
        password = cleaned_data.get('password')

        if login and password:
            user = self._authenticate_user(login, password)
            if not user:
                raise forms.ValidationError('Неверные логин или пароль.')

            self.user = user

        return cleaned_data

    def _authenticate_user(self, login, password):
        user = authenticate(username=login, password=password)
        if user:
            return user

        try:
            username = User.objects.get(email__iexact=login).username
        except User.DoesNotExist:
            return None

        return authenticate(username=username, password=password)

    def get_user(self):
        return getattr(self, 'user', None)


class UserProfileDataForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name')


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')


class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = User
        fields = ('username', 'email')
