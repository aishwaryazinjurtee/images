# pip install opencv-python numpy
import subprocess,sys
def need(m,p):   # installs the library automatically if it is missing (needs internet)
    try:
        __import__(m)
    except ImportError:
        print("installing",p,"...")
        if subprocess.call([sys.executable,"-m","pip","install",p])!=0:
            print("could not install",p,"- check internet and run again");sys.exit()
need("cv2","opencv-python")
need("skimage","scikit-image")
need("numpy","numpy")

import cv2
import numpy as np
import os

n1="frame1.jpg"   # <-- CHANGE: first image
if not os.path.exists(n1):
    print(n1,"not found -> using a sample image instead")
    from skimage import data
    cv2.imwrite("sample.jpg",cv2.cvtColor(data.astronaut(),cv2.COLOR_RGB2BGR));n1="sample.jpg"
n2="frame2.jpg"   # <-- CHANGE: second image of same scene (a little later). If missing, we shift image 1 ourselves
f1=cv2.imread(n1)
if f1 is None:
    print("image not found:",n1);exit()
if os.path.exists(n2):
    f2=cv2.imread(n2)
    f2=cv2.resize(f2,(f1.shape[1],f1.shape[0]))
else:
    print(n2,"not found -> making frame 2 by moving frame 1 by dx=5, dy=3")
    f2=cv2.warpAffine(f1,np.float32([[1,0,5],[0,1,3]]),(f1.shape[1],f1.shape[0]))
g1=cv2.cvtColor(f1,cv2.COLOR_BGR2GRAY)
g2=cv2.cvtColor(f2,cv2.COLOR_BGR2GRAY)

# sparse: Lucas-Kanade on corner points
p0=cv2.goodFeaturesToTrack(g1,100,0.3,7)
p1,st,_=cv2.calcOpticalFlowPyrLK(g1,g2,p0,None,winSize=(15,15),maxLevel=2)
a,b=p0[st==1],p1[st==1]
print("points tracked:",len(a))
print("mean motion: dx=%.2f dy=%.2f"%((b-a)[:,0].mean(),(b-a)[:,1].mean()))
out=f1.copy()
for (x0,y0),(x1,y1) in zip(a,b):
    cv2.arrowedLine(out,(int(x0),int(y0)),(int(x1),int(y1)),(0,255,0),2)   # motion arrows
cv2.imwrite("flow_arrows.png",out)

# dense: Farneback (motion of every pixel)
fl=cv2.calcOpticalFlowFarneback(g1,g2,None,0.5,5,25,5,7,1.5,0)
mag,ang=cv2.cartToPolar(fl[...,0],fl[...,1])
hsv=np.zeros_like(f1);hsv[...,1]=255
hsv[...,0]=ang*180/np.pi/2
hsv[...,2]=cv2.normalize(mag,None,0,255,cv2.NORM_MINMAX)
cv2.imwrite("flow_color.png",cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR))
print("dense median motion: dx=%.2f dy=%.2f"%(np.median(fl[...,0]),np.median(fl[...,1])))
print("saved: flow_arrows.png and flow_color.png")

# ================= THEORY =================
# What is it?
#  Optical flow finds how things MOVE between two frames: which direction and how many pixels.
#  Like watching a car in two photos taken one after another and measuring its movement.
# How it works:
#  Idea: a pixel keeps the same brightness after moving a little. From the brightness change in x, y
#  and time, we solve for the movement (dx,dy).
#  Lucas-Kanade (sparse): picks strong corner points and tracks only them in a small window. Fast.
#  Farneback (dense): finds movement for EVERY pixel. Slower but gives a full motion map.
# In our code: arrows image = Lucas-Kanade motion of corner points. Colour image = Farneback result
#  (colour = direction, brightness = speed). If only one image is given we shift it by (5,3) and
#  the code should report almost the same motion, which proves it works. For video, use two consecutive frames.
