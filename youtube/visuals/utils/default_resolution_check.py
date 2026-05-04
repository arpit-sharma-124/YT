import cv2

def res_check():
    video=r"D:\test case videos\video3_360p.mp4"
    cap = cv2.VideoCapture(video)
    ret, frame = cap.read()
    # while ret: 
    print(ret)
    if ret:
        height, width, channels = frame.shape
        print(width,height)
        

res_check()        