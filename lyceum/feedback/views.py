__all__ = ['feedback']

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import AuthorForm, FeedbackForm, FilesForm
from feedback.models import FeedbackFile


def _process_valid_forms(author_form, feedback_form, files_form, request):
    files = files_form.cleaned_data.get('files', [])

    #  а это стандартный путь создания модели
    author = author_form.save()
    feedback = feedback_form.save(commit=False)
    feedback.personal_data = author
    feedback.save()

    for f in files:
        FeedbackFile.objects.create(feedback=feedback, file=f)

    send_mail(
        'Ваше обращение получено',
        feedback.text,
        settings.DJANGO_MAIL,
        [author.mail],
        fail_silently=False,
    )

    messages.success(request, 'Форма успешно отправлена.')
    return redirect('feedback:feedback')


def feedback(request):
    # это надо, чтобы безопастно было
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
        return _process_valid_forms(
            author_form,
            feedback_form,
            files_form,
            request,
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
