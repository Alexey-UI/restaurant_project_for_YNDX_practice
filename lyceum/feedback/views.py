__all__ = ()


from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.db import transaction
from django.shortcuts import redirect, render
from django.views import View

from feedback.forms import AuthorForm, FeedbackForm, FilesForm
from feedback.models import FeedbackFile


class FeedbackView(View):
    template_name = 'feedback/feedback.html'

    def get(self, request):
        author_form = AuthorForm()
        feedback_form = FeedbackForm()
        files_form = FilesForm()

        return render(
            request,
            self.template_name,
            {
                'author_form': author_form,
                'feedback_form': feedback_form,
                'files_form': files_form,
                'form': [author_form, feedback_form, files_form],
            },
        )

    def post(self, request):
        author_form = AuthorForm(request.POST)
        feedback_form = FeedbackForm(request.POST)
        files_form = FilesForm(request.POST, request.FILES)

        if (
            author_form.is_valid()
            and feedback_form.is_valid()
            and files_form.is_valid()
        ):
            return self._process_valid_forms(
                author_form,
                feedback_form,
                files_form,
                request,
            )

        return render(
            request,
            self.template_name,
            {
                'author_form': author_form,
                'feedback_form': feedback_form,
                'files_form': files_form,
                'form': [author_form, feedback_form, files_form],
            },
        )

    def _process_valid_forms(
        self,
        author_form,
        feedback_form,
        files_form,
        request,
    ):
        files = files_form.cleaned_data.get('files', [])

        try:
            with transaction.atomic():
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

        except Exception:
            messages.error(request, 'Произошла ошибка при отправке формы.')
            return redirect('feedback:feedback')
