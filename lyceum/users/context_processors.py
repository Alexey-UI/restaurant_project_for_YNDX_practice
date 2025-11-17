from django.utils import timezone

from users.models import Profile


def birthday_users(request):
    today = timezone.localdate()

    celebrants = (
        Profile.objects.filter(
            user__is_active=True,
            birthday__day=today.day,
            birthday__month=today.month,
        )
        .select_related('user')
        .only('user__username', 'user__email')
    )

    celebrants_list = [
        {
            'username': profile.user.username,
            'email': profile.user.email,
        }
        for profile in celebrants
    ]

    return {'celebrants': celebrants_list}
