__all__ = ['ReverseMiddleware']

import re

from django.conf import settings


class ReverseMiddleware:
    counter = 0

    @staticmethod
    def reverse_words(text: str):
        def reverse_match(match):
            return match.group(0)[::-1]

        regex = r'(?<![\w])([А-Яа-яЁё]+)(?![\w])'
        return re.sub(regex, reverse_match, text)

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        ReverseMiddleware.counter += 1
        if not getattr(settings, 'ALLOW_REVERSE', True):
            return response

        if ReverseMiddleware.counter % 10 != 0:
            return response

        try:
            text = response.content.decode('utf-8')
        except Exception:
            return response

        reversed_text = self.reverse_words(text)
        response.content = reversed_text.encode('utf-8')

        return response
