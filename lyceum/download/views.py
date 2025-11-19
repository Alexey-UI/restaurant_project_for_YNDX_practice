__all__ = ()

import os
from pathlib import Path
from urllib.parse import unquote

from django.conf import settings
from django.core.exceptions import SuspiciousFileOperation
from django.http import FileResponse, Http404
from django.utils._os import safe_join
from django.views import View


class DownloadImageView(View):
    MIME_TYPES = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.webp': 'image/webp',
        '.svg': 'image/svg+xml',
        '.pdf': 'application/pdf',
    }

    def get(self, request, path):
        file_path = Path(unquote(path))

        if file_path.is_absolute():
            raise Http404('давай, отдыхай')

        try:
            full_path = safe_join(settings.MEDIA_ROOT, file_path)
        except (ValueError, SuspiciousFileOperation):
            raise Http404('давай, отдыхай')

        full_path = Path(full_path)

        if not full_path.exists() or not full_path.is_file():
            raise Http404('файла нема')

        ext = full_path.suffix.lower()
        content_type = self.MIME_TYPES.get(ext, 'application/octet-stream')

        return FileResponse(
            open(full_path, 'rb'),
            content_type=content_type,
            as_attachment=True,
            filename=os.path.basename(file_path),
        )
