__all__ = ['feedback']

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import AuthorForm, FeedbackForm, FilesForm
from feedback.models import Feedback, FeedbackFile, FeedbackPersonalData


def _handle_valid_forms(request, name, mail, text, files):
    author = FeedbackPersonalData.objects.create(
        name=name,
        mail=mail,
    )

    feedback_obj = Feedback.objects.create(
        personal_data=author,
        text=text,
    )

    for f in files:
        FeedbackFile.objects.create(feedback=feedback_obj, file=f)

    send_mail(
        'Ваше обращение получено',
        text,
        settings.DJANGO_MAIL,
        [author.mail],
        fail_silently=False,
    )

    messages.success(
        request,
        'Форма успешно отправлена.',
    )

    return redirect('feedback:feedback')


def feedback(request):
    author_form = AuthorForm(request.POST or None)
    feedback_form = FeedbackForm(request.POST or None)
    files_form = FilesForm(request.POST or None, request.FILES or None)

    if request.method == 'POST' and all(
        [
            author_form.is_valid(),
            feedback_form.is_valid(),
            files_form.is_valid(),
        ],
    ):
        name = author_form.cleaned_data.get('name')
        mail = author_form.cleaned_data.get('mail')
        text = feedback_form.cleaned_data.get('text')
        files = files_form.cleaned_data.get('files', [])

        return _handle_valid_forms(
            request,
            name,
            mail,
            text,
            files,
        )

    forms = [author_form, feedback_form, files_form]

    return render(
        request,
        'feedback/feedback.html',
        {
            'author_form': author_form,
            'feedback_form': feedback_form,
            'files_form': files_form,
            'forms': forms,
        },
    )
