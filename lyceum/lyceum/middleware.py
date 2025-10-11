import re

from django.conf import settings


class ReverseMiddleware:
    counter = 0

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if not getattr(settings, "ALLOW_REVERSE", True):
            return response

        ReverseMiddleware.counter += 1

        if ReverseMiddleware.counter % 10 != 0:
            return response

        try:
            text = response.content.decode("utf-8")
        except Exception:
            return response

        def reverse_text(match):
            return match.group(0)[::-1]

        regex = re.compile(r"(?<![\w])([А-Яа-яЁё]+)(?![\w])", flags=re.UNICODE)
        reversed_text = re.sub(regex, reverse_text, text)
        response.content = reversed_text.encode("utf-8")

        return response
