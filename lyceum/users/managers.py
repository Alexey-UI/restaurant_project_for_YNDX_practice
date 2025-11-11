__all__ = ()

from django.contrib.auth.models import UserManager as DjangoUserManager


class UserManager(DjangoUserManager):

    def get_queryset(self):
        return super().get_queryset().select_related('profile')

    def active(self):
        return self.get_queryset().filter(is_active=True)

    def by_mail(self, email: str):
        return self.get_queryset().filter(email__iexact=email).first()
