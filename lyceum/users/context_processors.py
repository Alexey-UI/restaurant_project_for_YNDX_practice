from django.utils import timezone

from users.models import Profile


def birthday_users(request):
    today = timezone.localdate()

    celebrants = [
        {'username': c['user__username'], 'email': c['user__email']}
        for c in Profile.objects.filter(
            user__is_active=True,
            birthday__day=today.day,
            birthday__month=today.month,
        )
        .select_related('user')
        .values('user__username', 'user__email')
    ]

    return {'celebrants': celebrants}
