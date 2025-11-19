__all__ = ()

import re

from django.contrib.auth.models import UserManager


def normalize_email(email: str) -> str:
    if not email:
        return email

    email = UserManager.normalize_email(email)

    email = email.strip().lower()
    local, _, domain = email.partition('@')

    local = re.sub(r'<[^>]*>', '', local)

    if domain in ('ya.ru', 'yandex.ru'):
        domain = 'yandex.ru'
        local = local.replace('.', '-')
    elif domain == 'gmail.com':
        local = local.replace('.', '')

    return f'{local}@{domain}'
