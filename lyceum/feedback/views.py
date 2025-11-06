__all__ = ['feedback']

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import FeedbackForm
from feedback.models import FeedbackFile, FeedbackPersonalData


def _get_personal_data(mail: str, name: str):
    personal_data, created = FeedbackPersonalData.objects.get_or_create(
        mail=mail,
        defaults={'name': name or ''},
    )

    if name and (not personal_data.name or personal_data.name != name):
        personal_data.name = name
        personal_data.save(update_fields=['name'])

    return personal_data


def _save_feedback_and_files(
    form: FeedbackForm,
    personal_data: FeedbackPersonalData,
    files,
):
    feedback_obj = form.save(commit=False)
    feedback_obj.personal_data = personal_data
    feedback_obj.save()

    for f in files:
        FeedbackFile.objects.create(feedback=feedback_obj, file=f)

    return feedback_obj


def _send_confirmation_email(recipient: str, message: str):
    sender = settings.DJANGO_MAIL
    if not sender or not recipient:
        return False

    try:
        send_mail(
            'Ваше обращение получено',
            message,
            sender,
            [recipient],
            fail_silently=False,
        )
        return True
    except Exception:
        return False


def feedback(request):
    if request.method != 'POST':
        form = FeedbackForm()
        return render(request, 'feedback/feedback.html', {'form': form})

    form = FeedbackForm(request.POST, request.FILES)
    if not form.is_valid():
        return render(request, 'feedback/feedback.html', {'form': form})

    name = form.cleaned_data.get('name')
    mail = form.cleaned_data.get('mail')
    text = form.cleaned_data.get('text') or 'текста не было'

    personal_data = _get_personal_data(mail, name)

    _save_feedback_and_files(
        form,
        personal_data,
        request.FILES.getlist('files'),
    )

    if not _send_confirmation_email(mail, text):
        messages.warning(
            request,
            'Форма сохранена, но не удалось отправить подтверждение на email.',
        )

    messages.success(request, 'Форма успешно отправлена.')
    return redirect('feedback:feedback')
