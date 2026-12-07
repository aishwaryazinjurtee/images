# pip install torch torchvision opencv-python   (first run needs internet to download the model)
import subprocess,sys
def need(m,p):   # installs the library automatically if it is missing (needs internet)
    try:
        __import__(m)
    except ImportError:
        print("installing",p,"...")
        if subprocess.call([sys.executable,"-m","pip","install",p])!=0:
            print("could not install",p,"- check internet and run again");sys.exit()
need("cv2","opencv-python")
need("torch","torch")
need("torchvision","torchvision")

import torch
import os
import cv2
from torchvision.models.detection import fasterrcnn_resnet50_fpn,FasterRCNN_ResNet50_FPN_Weights
from torchvision.transforms import functional as F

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

w=FasterRCNN_ResNet50_FPN_Weights.DEFAULT
m=fasterrcnn_resnet50_fpn(weights=w).eval()
cats=w.meta["categories"]
with torch.no_grad():
    o=m([F.to_tensor(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))])[0]

n=0
for b,l,s in zip(o["boxes"],o["labels"],o["scores"]):
    if s>0.7:
        x1,y1,x2,y2=map(int,b)
        print("%-12s score=%.2f box=(%d,%d,%d,%d)"%(cats[l],s,x1,y1,x2,y2))
        cv2.rectangle(img,(x1,y1),(x2,y2),(0,255,0),2)
        cv2.putText(img,"%s %.2f"%(cats[l],s),(x1,max(y1-5,12)),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),1)
        n+=1
print("total objects:",n)
cv2.imwrite("rcnn_out.jpg",img)   # outlined image saved
print("saved: rcnn_out.jpg")

# ================= THEORY =================
# What is it?
#  R-CNN family = "Region based CNN". First it guesses regions where an object MAY be,
#  then a CNN checks each region and decides the class and fixes the box.
# How it works (evolution):
#  R-CNN      : ~2000 region proposals (selective search) -> each cropped and sent to CNN. Accurate but very slow.
#  Fast R-CNN : CNN runs once on the whole image, regions are taken from the feature map. Faster.
#  Faster R-CNN: a small Region Proposal Network (RPN) makes the proposals itself. Fast and accurate.
# In our code: we use Faster R-CNN (ResNet50 backbone) from torchvision, already trained on COCO.
#  Steps: image -> tensor -> model gives boxes, labels, scores -> we keep score>0.7 -> draw boxes and save.
#  R-CNN is slower than YOLO but usually a bit more accurate.
