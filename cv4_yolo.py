# pip install ultralytics opencv-python   (first run needs internet to download yolov8n.pt)
import subprocess,sys
def need(m,p):   # installs the library automatically if it is missing (needs internet)
    try:
        __import__(m)
    except ImportError:
        print("installing",p,"...")
        if subprocess.call([sys.executable,"-m","pip","install",p])!=0:
            print("could not install",p,"- check internet and run again");sys.exit()
need("cv2","opencv-python")
need("ultralytics","ultralytics")

from ultralytics import YOLO
import os
import cv2

name="street.jpg"   # <-- CHANGE this to your image name (same folder as this code)
if not os.path.exists(name):
    print(name,"not found -> downloading a sample image")
    try:
        import urllib.request
        urllib.request.urlretrieve("https://ultralytics.com/images/bus.jpg","sample.jpg");name="sample.jpg"
    except Exception:
        print("could not download sample, put your own image here");exit()
img=cv2.imread(name)
if img is None:
    print("image not found:",name);exit()

m=YOLO("yolov8n.pt")   # small model trained on 80 COCO objects
r=m(img,conf=0.4)[0]
for b in r.boxes:
    x1,y1,x2,y2=map(int,b.xyxy[0])
    print("%-12s conf=%.2f box=(%d,%d,%d,%d)"%(m.names[int(b.cls[0])],float(b.conf[0]),x1,y1,x2,y2))
print("total objects:",len(r.boxes))
cv2.imwrite("yolo_out.jpg",r.plot())   # boxes + labels drawn and saved
print("saved: yolo_out.jpg")

# ================= THEORY =================
# What is it?
#  YOLO = "You Only Look Once". It finds WHAT objects are in a picture and WHERE (box) in a single pass,
#  so it is very fast (works for live video).
# How it works:
#  1. Image is resized (640x640) and passed once through a convolutional neural network.
#  2. The network divides the image into a grid. Each grid cell predicts boxes (x,y,w,h),
#     a confidence score and the class (person, car, dog...).
#  3. Many overlapping boxes appear for one object, so Non-Max Suppression keeps only the best box
#     (removes boxes that overlap too much, measured by IoU).
#  4. Boxes with confidence below 0.4 (our conf=0.4) are thrown away.
# In our code: YOLOv8 is already trained on the COCO dataset, so we only load it, run it on our image,
#  print each object with its confidence and box, and save the image with boxes drawn.
