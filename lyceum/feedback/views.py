__all__ = ['feedback']

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import FeedbackForm


def feedback(request):
    form = FeedbackForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        sender = settings.DJANGO_MAIL
        recipient = data['mail']
        message = data['text']

        send_mail(
            'Ваше обращение получено',
            message,
            sender,
            [recipient],
            fail_silently=False,
        )

        form.save()

        messages.success(request, 'Форма успешно отправлена.')
        return redirect('feedback:feedback')

    return render(
        request,
        'feedback/feedback.html',
        {'form': form},
    )
