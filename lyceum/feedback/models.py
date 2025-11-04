__all__ = ['Feedback']

from django.db import models


class Feedback(models.Model):
    name = models.CharField(max_length=100, verbose_name='имя')
    text = models.TextField(verbose_name='текст')
    mail = models.EmailField(verbose_name='почта')
    created_on = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время создания',
    )

    def __str__(self):
        return f'Имя: {self.name}, почта: {self.mail}'
