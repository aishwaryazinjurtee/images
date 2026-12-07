# pip install opencv-python scikit-image matplotlib
import subprocess,sys
def need(m,p):   # installs the library automatically if it is missing (needs internet)
    try:
        __import__(m)
    except ImportError:
        print("installing",p,"...")
        if subprocess.call([sys.executable,"-m","pip","install",p])!=0:
            print("could not install",p,"- check internet and run again");sys.exit()
need("cv2","opencv-python")
need("numpy","numpy")
need("matplotlib","matplotlib")
need("skimage","scikit-image")

import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.feature import hog
from skimage import exposure

name="photo.jpg"   # <-- CHANGE this to your image name (same folder as this code)
if not os.path.exists(name):
    print(name,"not found -> using a sample image instead")
    from skimage import data
    cv2.imwrite("sample.jpg",cv2.cvtColor(data.astronaut(),cv2.COLOR_RGB2BGR));name="sample.jpg"
img=cv2.imread(name,0)
if img is None:
    print("image not found:",name);exit()
img=cv2.resize(img,(64,128))   # standard HOG window 64 wide x 128 tall

f,hi=hog(img,orientations=9,pixels_per_cell=(8,8),cells_per_block=(2,2),block_norm="L2-Hys",visualize=True)
hi=exposure.rescale_intensity(hi,in_range=(0,hi.max()))
print("feature vector length:",len(f))
print("min=%.3f max=%.3f mean=%.3f"%(f.min(),f.max(),f.mean()))
print("first 9 values:",np.round(f[:9],3))

cv2.imwrite("hog_image.png",np.uint8(hi*255))   # saved hog picture
plt.subplot(1,2,1);plt.imshow(img,cmap="gray");plt.title("input");plt.axis("off")
plt.subplot(1,2,2);plt.imshow(hi,cmap="gray");plt.title("HOG");plt.axis("off")
plt.savefig("hog_compare.png");plt.show()
print("saved: hog_image.png and hog_compare.png")

# ================= THEORY =================
# What is it?
#  HOG turns an image into a list of numbers that describes the SHAPE of things in it
#  (edges and their directions). Famous for detecting walking people.
# How it works:
#  1. Resize image to 64x128 and find the gradient (how fast brightness changes) at every pixel.
#     Gradient gives edge strength and edge direction.
#  2. Divide image into small 8x8 pixel boxes called cells.
#  3. In each cell make a 9-bin histogram: how many edges point in each direction (0-180 degrees).
#  4. Group 2x2 cells into a block and normalise it, so light changes do not affect the result.
#  5. Join all block histograms into one long vector.
#     64x128 image -> 7x15=105 blocks x 4 cells x 9 bins = 3780 numbers.
# In our code: skimage hog() does all steps. We print the vector length (3780), save the HOG picture
#  (white lines show edge directions) and feed-ready numbers to a classifier like SVM.
