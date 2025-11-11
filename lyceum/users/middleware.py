__all__ = ()

from django.utils.deprecation import MiddlewareMixin

from users.models import User


class UserProxyMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if hasattr(request, 'user') and request.user.is_authenticated:
            request.user = User.objects.get(pk=request.user.pk)
