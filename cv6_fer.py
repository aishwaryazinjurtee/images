# pip install deepface opencv-python   (first run needs internet to download the emotion model)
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
need("tf_keras","tf-keras")
need("deepface","deepface")

import os
import cv2
from deepface import DeepFace

name="face.jpg"   # <-- CHANGE this to your image name (same folder as this code)
if not os.path.exists(name):
    print(name,"not found -> using a sample image instead")
    from skimage import data
    cv2.imwrite("sample.jpg",cv2.cvtColor(data.astronaut(),cv2.COLOR_RGB2BGR));name="sample.jpg"
img=cv2.imread(name)
if img is None:
    print("image not found:",name);exit()

fc=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
faces=fc.detectMultiScale(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),1.1,5)
print("faces found:",len(faces))

for i,(x,y,w,h) in enumerate(faces,1):
    r=DeepFace.analyze(img[y:y+h,x:x+w],actions=["emotion"],enforce_detection=False)[0]
    e=r["dominant_emotion"]
    print("face",i,"->",e.upper())
    for k,v in sorted(r["emotion"].items(),key=lambda a:-a[1]):
        print("   %-9s %6.2f %%"%(k,v))
    cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)   # face outlined
    cv2.putText(img,e,(x,max(y-10,15)),cv2.FONT_HERSHEY_SIMPLEX,0.9,(0,255,0),2)
cv2.imwrite("emotion_out.jpg",img)
print("saved: emotion_out.jpg")

# ================= THEORY =================
# What is it?
#  Facial Expression Recognition tells the emotion on a face: happy, sad, angry, surprise, fear,
#  disgust or neutral.
# How it works:
#  1. Face detection: Haar cascade slides small black/white patterns over the image and finds faces fast.
#  2. The face is cropped (only the face part is given to the next step).
#  3. A CNN trained on thousands of labelled faces looks at eyebrows, eyes, mouth shape etc.
#  4. It gives a probability for each of the 7 emotions; the highest one is the answer.
# In our code: Haar (OpenCV) finds and outlines faces, DeepFace gives emotion percentages for each face,
#  and we write the emotion on the image and save it.
