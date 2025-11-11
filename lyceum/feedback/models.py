__all__ = ()

from django.conf import settings
from django.db import models


class FeedbackPersonalData(models.Model):
    name = models.CharField(max_length=100, verbose_name='имя', blank=True)
    mail = models.EmailField(verbose_name='почта')

    class Meta:
        verbose_name = 'персональные данные'
        verbose_name_plural = 'персональные данные'

    def __str__(self):
        return f'{self.name or "Без имени"} ({self.mail})'


class Feedback(models.Model):
    class Status(models.TextChoices):
        RECEIVED = 'получено'
        IN_PROGRESS = 'в обработке'
        ANSWERED = 'ответ дан'

    personal_data = models.OneToOneField(
        FeedbackPersonalData,
        on_delete=models.PROTECT,
        related_name='feedbacks',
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

    def upload_to(self, filename):
        return f'uploads/{self.feedback_id}/{filename}'

    file = models.FileField(
        upload_to=upload_to,
        verbose_name='файл',
    )

    class Meta:
        verbose_name = 'файл обращения'
        verbose_name_plural = 'файлы обращений'


class StatusLog(models.Model):
    class Status(models.TextChoices):
        RECEIVED = Feedback.Status.RECEIVED
        IN_PROGRESS = Feedback.Status.IN_PROGRESS
        ANSWERED = Feedback.Status.ANSWERED

    feedback = models.ForeignKey(
        Feedback,
        on_delete=models.CASCADE,
        related_name='status_logs',
        verbose_name='обращение',
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='пользователь',
    )
    timestamp = models.DateTimeField(
        auto_now_add=True,
        verbose_name='дата/время',
    )
    from_field = models.CharField(
        max_length=20,
        choices=Status.choices,
        db_column='from',
        default=Status.RECEIVED,
        verbose_name='из статуса',
    )
    to = models.CharField(
        max_length=20,
        choices=Status.choices,
        db_column='to',
        default=Status.RECEIVED,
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


# для совместимости
def feedback_upload_path(instance, filename):
    return f'uploads/{instance.feedback.id}/{filename}'
