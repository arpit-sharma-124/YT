import mimetypes

def is_video(file):
    mime_type, _ = mimetypes.guess_type(file.name)
    return mime_type and mime_type.startswith('video')