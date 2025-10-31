__all__ = ['download_image']

import os
from urllib.parse import unquote

from django.conf import settings
from django.http import FileResponse, Http404


def download_image(request, path):
    file_path = unquote(path)
    media_root = getattr(settings, 'MEDIA_ROOT', '')
    full_path = os.path.join(media_root, file_path)

    if not os.path.exists(full_path) or not os.path.isfile(full_path):
        raise Http404('файла нема')

    response = FileResponse(
        open(full_path, 'rb'),
        content_type='image/jpg',
        as_attachment=True,
        filename=os.path.basename(file_path),
    )

    return response
