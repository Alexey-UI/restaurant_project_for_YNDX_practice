__all__ = ()

import re

from django.conf import settings


WORD_REGEX = re.compile(r'(?<![\w])([А-Яа-яЁё]+)(?![\w])')


class ReverseMiddleware:
    counter = 0

    @staticmethod
    def reverse_words(text: str):
        def reverse_match(match):
            return match.group(0)[::-1]

        return WORD_REGEX.sub(reverse_match, text)

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if not settings.ALLOW_REVERSE:
            return response

        ReverseMiddleware.counter += 1

        if ReverseMiddleware.counter % 10 != 0:
            return response

        try:
            text = response.content.decode(response.charset)
        except Exception:
            return response

        reversed_text = self.reverse_words(text)
        charset = response.charset or 'utf-8'
        response.content = reversed_text.encode(charset)

        return response
