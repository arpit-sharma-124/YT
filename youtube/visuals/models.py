from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    username=models.CharField(unique=True,max_length=50)
    password=models.CharField(max_length=20)

    def __str__(self):
        return self.username




class Main_videos(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    file=models.FileField(upload_to ='uploads/')
    hls=models.TextField(default=None,null=True, blank=True)
    content=models.CharField(max_length=200,default=None)

    def __str__(self):
        return self.user.username
    




class Video_streaming(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    video=models.ForeignKey(Main_videos,on_delete=models.CASCADE)
    video480=models.FileField(upload_to='videos/480p/', null=True, blank=True)
    video720=models.FileField(upload_to='videos/720p/', null=True, blank=True)
    video1080=models.FileField(upload_to='videos/1080p/', null=True, blank=True)

    def __str__(self):
        return f"{self.user.username}--->{self.video}"
    
