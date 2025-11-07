__all__ = ['feedback']

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import AuthorForm, FeedbackForm, FilesForm
from feedback.models import FeedbackFile


def feedback(request):
    if request.method == 'POST':
        author = AuthorForm(request.POST)
        content = FeedbackForm(request.POST)
        files = FilesForm(request.POST, request.FILES)

        if all(
            [
                author.is_valid(),
                content.is_valid(),
                files.is_valid(),
            ],
        ):
            author_data = author.cleaned_data
            feedback_data = content.cleaned_data
            files_data = files.cleaned_data.get('files', [])

            author_obj = author.save(commit=False)
            author_obj.name = author_data['name']
            author_obj.mail = author_data['mail']
            author_obj.save()

            feedback_obj = content.save(commit=False)
            feedback_obj.text = feedback_data['text']
            feedback_obj.personal_data = author_obj
            feedback_obj.save()

            for f in files_data:
                FeedbackFile.objects.create(feedback=feedback_obj, file=f)

            send_mail(
                'Ваше обращение получено',
                feedback_obj.text,
                settings.DJANGO_MAIL,
                [author_obj.mail],
                fail_silently=False,
            )

            messages.success(request, 'Форма успешно отправлена.')
            return redirect('feedback:feedback')
    else:
        author = AuthorForm()
        content = FeedbackForm()
        files = FilesForm()

    forms = [author, content, files]

    return render(
        request,
        'feedback/feedback.html',
        {
            'author_form': author,
            'feedback_form': content,
            'files_form': files,
            'forms': forms,
        },
    )
