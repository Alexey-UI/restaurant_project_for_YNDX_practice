__all__ = ['FeedbackPersonalData', 'Feedback', 'FeedbackFile', 'StatusLog']

from django.conf import settings
from django.db import models


def feedback_upload_path(instance, filename):
    return f'uploads/{instance.feedback.id}/{filename}'


class FeedbackPersonalData(models.Model):
    name = models.CharField(max_length=100, verbose_name='имя', blank=True)
    mail = models.EmailField(verbose_name='почта', unique=True)

    class Meta:
        verbose_name = 'персональные данные'
        verbose_name_plural = 'персональные данные'


class Feedback(models.Model):
    class Status(models.TextChoices):
        RECEIVED = 'получено'
        IN_PROGRESS = 'в обработке'
        ANSWERED = 'ответ дан'

    personal_data = models.ForeignKey(
        FeedbackPersonalData,
        on_delete=models.CASCADE,
        related_name='feedbacks',
        null=True,
        verbose_name='персональные данные',
    )

    text = models.TextField(verbose_name='текст')
    created_on = models.DateTimeField(
        auto_now_add=True,
        verbose_name='дата и время создания',
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.RECEIVED,
        verbose_name='статус обработки',
    )

    class Meta:
        verbose_name = 'обращение'
        verbose_name_plural = 'обращения'

    def __str__(self):
        return f'Обращение {self.pk} ({self.personal_data})'


class FeedbackFile(models.Model):
    feedback = models.ForeignKey(
        Feedback,
        on_delete=models.CASCADE,
        related_name='files',
        verbose_name='фидбек',
    )
    file = models.FileField(
        upload_to=feedback_upload_path,
        verbose_name='файл',
    )

    class Meta:
        verbose_name = 'файл обращения'
        verbose_name_plural = 'файлы обращений'


class StatusLog(models.Model):
    feedback = models.ForeignKey(
        Feedback,
        on_delete=models.CASCADE,
        related_name='status_logs',
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    timestamp = models.DateTimeField(auto_now_add=True)
    from_field = models.CharField(
        max_length=20,
        db_column='from',
        default='получено',
        verbose_name='из статуса',
    )
    to = models.CharField(
        max_length=20,
        db_column='to',
        default='получено',
        verbose_name='в статус',
    )

    class Meta:
        verbose_name = 'лог изменения статуса'
        verbose_name_plural = 'логи изменений статусов'

    def __str__(self):
        return (
            f'{self.feedback} — {self.from_field} --> {self.to} '
            f'({self.timestamp:%Y-%m-%d %H:%M})'
        )
