__all__ = ()

import re


def normalize_email(email: str) -> str:
    email = email.strip().lower()
    local, _, domain = email.partition('@')

    local = re.sub(r'<[^>]*>', '', local)

    if domain in ('ya.ru', 'yandex.ru'):
        domain = 'yandex.ru'
        local = local.replace('.', '-')
    elif domain == 'gmail.com':
        local = local.replace('.', '')

    return f'{local}@{domain}'
