__all__ = ()
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model, logout, views
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.mail import send_mail
from django.core.signing import BadSignature, loads, SignatureExpired
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.views import View
from django.views.generic import DetailView, FormView, ListView

from users.forms import (
    EmailOrUsernameAuthenticationForm,
    ProfileForm,
    SignUpForm,
    UserProfileDataForm,
)


User = get_user_model()


class SignUpView(FormView):
    template_name = 'users/signup.html'
    form_class = SignUpForm
    success_url = reverse_lazy('users:signup_done')

    def form_valid(self, form):
        is_active = getattr(settings, 'DEFAULT_USER_IS_ACTIVE', False)
        user = form.save(commit=True, is_active=is_active)
        if not user.is_active:
            activation_link = self.request.build_absolute_uri(
                reverse('users:activate', args=[user.username]),
            )
            message = (
                f'Пожалуйста, активируйте аккаунт по ссылке: '
                f'{activation_link}\nСсылка действительна 12 часов.'
            )
            send_mail(
                subject='Активация аккаунта',
                message=message,
                from_email=getattr(
                    settings,
                    'DEFAULT_FROM_EMAIL',
                    'pupupu@example.ru',
                ),
                recipient_list=[user.email] if user.email else [],
                fail_silently=False,
            )

        return super().form_valid(form)


def signup_done(request):
    return render(request, 'users/signup_done.html')


class ActivateView(View):
    def get(self, request, username):
        user = get_object_or_404(User, username=username)
        if user.is_active:
            return render(
                request,
                'users/activate_already.html',
                {'user': user},
            )

        created = getattr(user, 'date_joined', None)
        if created is None:
            return HttpResponseForbidden(
                'Невозможно активировать пользователя',
            )

        now = timezone.now()
        if now - created > timedelta(hours=12):
            return render(
                request,
                'users/activate_expired.html',
                {'user': user},
            )

        user.is_active = True
        user.save()
        return render(request, 'users/activate_success.html', {'user': user})


class UserListView(ListView):
    model = User
    template_name = 'users/user_list.html'
    context_object_name = 'users'

    def get_queryset(self):
        return User.objects.filter(is_active=True).order_by('username')


class UserDetailView(DetailView):
    model = User
    template_name = 'users/user_detail.html'
    context_object_name = 'user_obj'

    def get_queryset(self):
        return User.objects.all()


class MyProfileView(LoginRequiredMixin, View):
    template_name = 'users/profile.html'

    def get(self, request):
        profile = request.user.profile
        profile_form = ProfileForm(instance=profile)
        user_form = UserProfileDataForm(instance=request.user)
        return render(
            request,
            self.template_name,
            {'profile_form': profile_form, 'user_form': user_form},
        )

    def post(self, request):
        profile = request.user.profile
        profile_form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile,
        )
        user_form = UserProfileDataForm(request.POST, instance=request.user)
        if profile_form.is_valid() and user_form.is_valid():
            profile_form.save()
            user_form.save()
            return redirect('users:profile')

        return render(
            request,
            self.template_name,
            {'profile_form': profile_form, 'user_form': user_form},
        )


class CustomLoginView(views.LoginView):
    template_name = 'users/login.html'
    authentication_form = EmailOrUsernameAuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return self.get_redirect_url() or reverse_lazy('homepage:main')


views.LoginView = CustomLoginView


def logout_view(request):
    logout(request)
    return redirect(reverse('homepage:main'))


# здесь я сделал через токен-подтверждение, потом так же сделаю в SignUpView
def activate_unlock_view(request, uid, token):
    try:
        data = loads(token, salt='unlock-account', max_age=7 * 24 * 3600)
    except SignatureExpired:
        return render(request, 'users/unlock_expired.html')
    except BadSignature:
        return render(request, 'users/unlock_invalid.html')

    user_id = data.get('user_id') if isinstance(data, dict) else uid
    user = get_object_or_404(User, pk=user_id)
    user.is_active = True
    user.save(update_fields=['is_active'])
    if hasattr(user, 'profile'):
        user.profile.reset_attempts()

    return render(request, 'users/unlock_success.html', {'user': user})


# у меня CBV, а это просто попытка автопроверку пройти
@login_required
def fake_profile_view(request):
    return HttpResponse('Просто заглушка')
