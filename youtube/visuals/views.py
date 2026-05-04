from django.shortcuts import render,redirect
from .models import User,Main_videos,Video_streaming
from django.contrib.auth import authenticate, login,logout
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from visuals.utils.resolution_maker import convert_video
from .utils.extension_checker import is_video
# from .utils.internet import test_internet_speed
from django.http import FileResponse
import os
from django.core.files import File
from .utils.hls import convert_to_hls
from .utils.url_setter import to_media_url
from .utils.custom_resolution_converter import converting_for_download
# Create your views here.




def Register(request):
    if request.method=="POST":
        user=request.POST.get("username")
        if User.objects.filter(username=user).exists():
            return JsonResponse({
                "status": False,
                "message": "Username already exists"
                })
        
        password=request.POST.get("password")
        user=User.objects.create(username=user)
        user.set_password(password)
        user.save()

        return redirect("login")
    return render(request,"index.html")




def login_view(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(request,username=username,password=password)
        
        if not(User.objects.filter(username=username).exists()):
            return JsonResponse({"status":False,"message":"USER NOT REGISTERED"})
        if user is not None:
            login(request,user)
            return redirect("home")
        else:
            return JsonResponse({"status":"False","message":"Password incorrect"})
    return render(request,"login.html")



def logout_view(request):
    logout(request)
    return redirect("login")



@login_required
def home(request):
    user=request.user
    # downloading,uploading=test_internet_speed()


    # videos -->main function--->AJAX--->DASH-->timer--->internet
    videos=Main_videos.objects.all().order_by("-id")
    # print(len(videos))

    
    context={"user":user,"videos":videos}
    return render(request,"home.html",context)


def video_play(request,id):
    video=Main_videos.objects.get(id=id)
    download=Video_streaming.objects.get(video=id)
    path_for_480=(download.video480.path)
    path_for_720=(download.video720.path)
    path_for_360=(download.video1080.path)
    path_for_360 = to_media_url(path_for_360)
    path_for_480 = to_media_url(path_for_480)
    path_for_720 = to_media_url(path_for_720)
    print("-"*100)
    print(path_for_720)
    print("-"*100)
    return render(request,"video_details.html",{"video":video,"path_for_480": path_for_480,"path_for_360": path_for_360,"path_for_720": path_for_720})



def download(request,id):
    video=Main_videos.objects.get(id=id)
    if request.method=="POST":
        height=int(request.POST.get("height"))
        input_path=video.file.path
        print("-"*100)
        print("input path --> "+input_path)
        print("-"*100)
        output_path=converting_for_download(input_path,height)
        print("-"*100)
        print("output path --> "+output_path)
        print("-"*100)
        file = open(output_path, 'rb')
        return FileResponse(file, as_attachment=True, filename='video.mp4')
        # pass
     
    context={"video":video}
    return render(request,"download.html",context)




@login_required
def create(request):
    if request.method=="POST":
        user=request.user
        video=request.FILES.get("video")
        
        if not(is_video(video)):
            return JsonResponse({"status":False,"message":"Only videos allowed"})
        
        content=request.POST.get("content")
        main_video=Main_videos.objects.create(user=user,file=video,content=content)
        
        input_path = main_video.file.path
        output_dir = f"media/hls/{main_video.id}"
        hls_url= f"/media/hls/{main_video.id}/master.m3u8"
        main_video.hls=hls_url
        main_video.save()
        convert_to_hls(input_path,output_dir)

        v480, v720, v1080 = convert_video(input_path)
        stream = Video_streaming.objects.create(user=request.user,video=main_video)

# 480p
        with open(v480, 'rb') as f:
            stream.video480.save(os.path.basename(v480), File(f), save=False)

# 720p
        with open(v720, 'rb') as f:
            stream.video720.save(os.path.basename(v720), File(f), save=False)

# 1080p
        with open(v1080, 'rb') as f:
            stream.video1080.save(os.path.basename(v1080), File(f), save=False)
        stream.save()
        
        os.remove(v480)
        os.remove(v720)
        os.remove(v1080)

        return redirect("home")
    
    return render(request,"create.html")


