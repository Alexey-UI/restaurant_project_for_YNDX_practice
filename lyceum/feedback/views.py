__all__ = ['feedback']

from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import FeedbackForm


def feedback(request):
    form = FeedbackForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        feedback_obj = form.save()
        sender = settings.DJANGO_MAIL
        recipient = feedback_obj.mail
        message = feedback_obj.text

        send_mail(
            'Ваше обращение получено',
            message,
            sender,
            [recipient],
            fail_silently=False,
        )

        return redirect(f'{request.path}?sent={True}')

    return render(request, 'feedback/feedback.html', {'form': form})
