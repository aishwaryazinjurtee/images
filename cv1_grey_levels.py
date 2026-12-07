# pip install opencv-python numpy matplotlib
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
need("matplotlib","matplotlib")

import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

name="photo.jpg"   # <-- CHANGE this to your image name (keep image in same folder as this code)
if not os.path.exists(name):
    print(name,"not found -> using a sample image instead")
    from skimage import data
    cv2.imwrite("sample.jpg",cv2.cvtColor(data.astronaut(),cv2.COLOR_RGB2BGR));name="sample.jpg"
img=cv2.imread(name,0)   # 0 = read as grey image
if img is None:
    print("image not found:",name);exit()

neg=255-img
c=255/np.log(1+float(img.max()))
lg=np.uint8(c*np.log(1+img.astype(float)))
g5=np.uint8(255*(img/255.0)**0.5)
g2=np.uint8(255*(img/255.0)**2.0)
mn,mx=int(img.min()),int(img.max())
st=np.uint8((img-mn)/max(mx-mn,1)*255)
_,th=cv2.threshold(img,127,255,cv2.THRESH_BINARY)
eq=cv2.equalizeHist(img)

res={"original":img,"negative":neg,"log":lg,"gamma_0.5":g5,"gamma_2.0":g2,"contrast_stretch":st,"threshold":th,"hist_equalize":eq}
plt.figure(figsize=(12,6))
for i,(k,v) in enumerate(res.items()):
    cv2.imwrite("out_"+k+".png",v)   # every result saved as image
    print("%-17s mean=%6.1f  std=%6.1f"%(k,v.mean(),v.std()))
    plt.subplot(2,4,i+1);plt.imshow(v,cmap="gray",vmin=0,vmax=255);plt.title(k);plt.axis("off")
plt.tight_layout();plt.savefig("all_transforms.png");plt.show()
print("saved: out_*.png and all_transforms.png")

# ================= THEORY =================
# What is it?
#  A grey level transformation changes the brightness value of every pixel using a rule
#  s = T(r)  (r = old pixel value 0-255, s = new value). Used to make images clearer.
# How it works (each one in simple words):
#  Negative      : s=255-r. Dark becomes bright and bright becomes dark (like a photo negative).
#  Log           : s=c*log(1+r). Stretches dark areas so hidden dark details become visible.
#  Power-law     : s=255*(r/255)^gamma. gamma<1 makes image brighter, gamma>1 makes it darker.
#  Contrast stretch: spreads the used range (min..max) to the full 0..255 so image looks sharper.
#  Threshold     : pixel above 127 -> white, else black. Gives a pure black and white image.
#  Hist equalize : spreads the pixel values evenly over the whole range, improves contrast automatically.
# In our code: we read the image in grey, apply each rule with numpy, print mean (brightness)
#  and std (contrast) of each result, and save every output as an image + one combined picture.
