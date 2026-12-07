# pip install opencv-python numpy matplotlib
# HOW TO USE: run once -> it shows the prompt. Give it to different text-to-image tools (DALL-E, Gemini,
# Stable Diffusion...), save each image in folder "img_out" named after the tool (dalle.png ...), run again. Works offline after that.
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

import os,csv
import cv2
import numpy as np
import matplotlib.pyplot as plt

prompt="A fluffy orange cat sitting on a window sill at sunset, watercolor style"   # <-- change if your college gives its own prompt
print("PROMPT (give this to every text-to-image tool):\n"+prompt+"\n")
fol="img_out"
if not os.path.exists(fol):
    os.mkdir(fol);print("folder",fol,"created. Save each tool's image in it (name = tool, e.g. dalle.png) and run again.");exit()
fs=[f for f in sorted(os.listdir(fol)) if f.lower().endswith((".png",".jpg",".jpeg",".webp"))]
if not fs:
    print("no images in",fol);exit()

def ask(q):
    try:
        v=input(q)
        return int(v) if v.strip() else 3
    except (EOFError,ValueError):
        return 3

rows=[];ims=[]
for f in fs:
    im=cv2.imread(fol+"/"+f)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    b,gr,r=[im[...,i].astype(float) for i in range(3)]
    rg=np.abs(r-gr);yb=np.abs(0.5*(r+gr)-b)
    col=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)   # colorfulness
    sh=cv2.Laplacian(g,cv2.CV_64F).var()   # sharpness
    print("--",f)
    ad=ask("  prompt adherence (1-5, enter=3): ");ql=ask("  visual quality (1-5, enter=3): ")
    rows.append([f,"%dx%d"%(im.shape[1],im.shape[0]),round(g.mean(),1),round(g.std(),1),round(sh,1),round(col,1),ad,ql,ad+ql])
    ims.append(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))

h=["image","size","bright","contrast","sharp","color","adher","quality","total/10"]
print("\n"+"".join("%-12s"%x for x in h))
for r in rows:print("".join("%-12s"%x for x in r))
print("\nbest result:",max(rows,key=lambda r:r[-1])[0])
csv.writer(open("image_compare.csv","w",newline="")).writerows([h]+rows)

plt.figure(figsize=(4*len(ims),4))
for i,(im,r) in enumerate(zip(ims,rows)):
    plt.subplot(1,len(ims),i+1);plt.imshow(im);plt.axis("off");plt.title("%s\nscore %d/10"%(r[0],r[-1]))
plt.tight_layout();plt.savefig("image_compare.png");plt.show()
print("saved: image_compare.csv and image_compare.png")

# ================= THEORY =================
# What is it?
#  Text-to-image AI (DALL-E, Stable Diffusion, Midjourney, Imagen) makes a picture from a written description.
# How it works (simple):
#  Model starts from random noise (like TV static) and removes noise step by step, guided by your text,
#  until a picture matching the description appears. This is called a diffusion model. It learned from
#  millions of image-caption pairs, so it knows what "orange cat" or "sunset" looks like.
#  Better prompt (subject + style + lighting + details) = better picture.
# How the analysis works in our code:
#  For each image we measure: size, brightness (mean), contrast (std), sharpness (Laplacian variance:
#  higher = sharper) and colorfulness. Prompt adherence and quality are judged by YOU (1-5) because
#  a program cannot know what you wanted. Then we print a table, find the best one and save a side
#  by side picture of all results.
# Common problems to mention: wrong fingers/hands, garbled text in images, bias, copyrighted styles.
