import os
from django.conf import settings
def to_media_url(absolute_path):
        relative = os.path.relpath(absolute_path, settings.MEDIA_ROOT)
        return settings.MEDIA_URL + relative.replace("\\", "/")  # fix Wind