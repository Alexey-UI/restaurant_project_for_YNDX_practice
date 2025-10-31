__all__ = ['download_image']

import os
from pathlib import Path
from urllib.parse import unquote

from django.conf import settings
from django.http import FileResponse, Http404


def download_image(request, path):
    file_path = unquote(path)
    full_path = Path(settings.MEDIA_ROOT) / file_path

    if file_path.exists() and file_path.is_file():
        raise Http404('файла нема')

    response = FileResponse(
        open(full_path, 'rb'),
        content_type='image/jpg',
        as_attachment=True,
        filename=os.path.basename(file_path),
    )

    return response
