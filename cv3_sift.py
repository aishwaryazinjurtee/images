# pip install opencv-python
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

import os
import cv2

name="photo.jpg"   # <-- CHANGE this to your image name (same folder as this code)
if not os.path.exists(name):
    print(name,"not found -> using a sample image instead")
    from skimage import data
    cv2.imwrite("sample.jpg",cv2.cvtColor(data.astronaut(),cv2.COLOR_RGB2BGR));name="sample.jpg"
img=cv2.imread(name)
if img is None:
    print("image not found:",name);exit()
g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

s=cv2.SIFT_create()
kp,des=s.detectAndCompute(g,None)
print("keypoints:",len(kp))
print("descriptor shape:",des.shape)
out=cv2.drawKeypoints(img,kp,None,flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
cv2.imwrite("sift_keypoints.png",out)   # keypoints outlined (circle = size, line = direction)

# rotate + shrink same image to test invariance
h,w=g.shape
m=cv2.getRotationMatrix2D((w/2,h/2),30,0.7)
g2=cv2.warpAffine(g,m,(w,h))
kp2,des2=s.detectAndCompute(g2,None)
mt=cv2.BFMatcher().knnMatch(des,des2,k=2)
good=[a for a,b in mt if a.distance<0.75*b.distance]   # ratio test
print("keypoints in rotated img:",len(kp2))
print("good matches:",len(good))
cv2.imwrite("sift_matches.png",cv2.drawMatches(g,kp,g2,kp2,good[:50],None))
print("saved: sift_keypoints.png and sift_matches.png")

# ================= THEORY =================
# What is it?
#  SIFT finds interesting spots (corners, blobs) in an image and describes each with 128 numbers.
#  The same spot gets nearly the same numbers even if the photo is zoomed or rotated.
# How it works:
#  1. Blur image at many levels and sizes, so spots are found at every scale (scale invariant).
#  2. Keep points that stand out from their neighbours; flat areas are ignored.
#  3. Give each point a direction from the edges around it (rotation invariant).
#  4. Look at the 16x16 patch around it, split into 4x4 cells, 8 direction bins each: 4*4*8=128 numbers.
# In our code: detectAndCompute gives keypoints + 128-number descriptors. We rotate/shrink the image,
#  match descriptors with BFMatcher and keep only matches clearly better than the 2nd best (ratio 0.75).
#  Many good matches after rotation/shrinking proves SIFT works. Used in panorama stitching, object matching.
