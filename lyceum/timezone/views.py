from http import HTTPStatus
import json
from zoneinfo import available_timezones

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def set_timezone(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse(
                {'status': 'error', 'message': 'invalid JSON'},
                status=HTTPStatus.BAD_REQUEST,
            )

        tzname = data.get('timezone')
        if tzname and tzname in available_timezones():
            request.session['django_timezone'] = tzname
            return JsonResponse({'status': 'ok'})

        return JsonResponse(
            {'status': 'error', 'message': 'invalid timezone'},
            status=HTTPStatus.BAD_REQUEST,
        )

    return JsonResponse(
        {'status': 'error', 'message': 'invalid method'},
        status=HTTPStatus.BAD_REQUEST,
    )
