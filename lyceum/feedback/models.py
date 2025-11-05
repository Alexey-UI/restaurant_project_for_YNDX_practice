__all__ = ['Feedback']

from django.contrib.auth import get_user_model
from django.db import models


class Feedback(models.Model):
    class Status(models.TextChoices):
        RECEIVED = 'получено'
        IN_PROGRESS = 'в обработке'
        ANSWERED = 'ответ дан'

    name = models.CharField(max_length=100, verbose_name='имя')
    text = models.TextField(verbose_name='текст')
    mail = models.EmailField(verbose_name='почта')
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

    def __str__(self):
        return f'Имя: {self.name}, почта: {self.mail}'


class StatusLog(models.Model):
    feedback = models.ForeignKey(
        Feedback,
        on_delete=models.CASCADE,
        related_name='status_logs',
    )
    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    timestamp = models.DateTimeField(auto_now_add=True)
    from_status = models.CharField(max_length=20)
    to_status = models.CharField(max_length=20)

    class Meta:
        verbose_name = 'лог изменения статуса'
        verbose_name_plural = 'логи изменений статусов'

    def __str__(self):
        return (
            f'{self.feedback} — {self.from_status} --> {self.to_status} '
            f'({self.timestamp:%Y-%m-%d %H:%M})'
        )
