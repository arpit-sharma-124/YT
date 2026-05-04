from django.contrib import admin
from .models import User,Main_videos,Video_streaming
# Register your models here.
admin.site.register(User)
admin.site.register(Main_videos)
admin.site.register(Video_streaming)