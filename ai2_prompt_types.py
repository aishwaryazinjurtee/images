# pip install matplotlib
# HOW TO USE: run once -> it shows 5 prompts (different types, same topic). Ask each to an AI and save the reply
# in folder "prompt_out" with the file name shown (zero_shot.txt, role.txt ...), then run again. Works offline after that.
import subprocess,sys
def need(m,p):   # installs the library automatically if it is missing (needs internet)
    try:
        __import__(m)
    except ImportError:
        print("installing",p,"...")
        if subprocess.call([sys.executable,"-m","pip","install",p])!=0:
            print("could not install",p,"- check internet and run again");sys.exit()
need("matplotlib","matplotlib")

import os,re,csv
import matplotlib.pyplot as plt

topic="Photosynthesis"   # <-- change topic if your college gives another one
dk="sunlight,water,carbon dioxide,glucose,oxygen,chlorophyll"   # <-- keywords of your topic (used to check completeness)
types={
 "zero_shot":"Explain %s.",
 "instruction":"Explain %s in exactly 3 sentences for a Class 8 student.",
 "role":"You are a biology teacher. Explain %s to your class using a simple everyday example.",
 "few_shot":"Q: What is respiration?\nA: Cells release energy from food.\nQ: What is %s?\nA:",
 "cot":"Explain %s step by step, from the inputs to the final outputs.",
}
print("PROMPTS (ask each one to the AI, save the reply with the file name shown):\n")
for k,v in types.items():print("[%s.txt]\n%s\n"%(k,v%topic))
fol="prompt_out"
if not os.path.exists(fol):
    os.mkdir(fol);print("folder",fol,"created. Save the replies in it and run again.");exit()
fs=[f for f in os.listdir(fol) if f.endswith(".txt")]
if not fs:
    print("no replies found in",fol);exit()
try:
    kw=input("keywords to check (enter = %s): "%dk)
except EOFError:
    kw=""
kw=[k.strip().lower() for k in (kw or dk).split(",") if k.strip()]

rows=[]
for f in sorted(fs):
    t=open(fol+"/"+f,encoding="utf8").read()
    w=t.split()
    s=[x for x in re.split(r"[.!?]+",t) if x.strip()]
    ls=len([l for l in t.splitlines() if re.match(r"\s*([-*•]|\d+[.)]|step)",l,re.I)])   # bullet/step lines
    hit=sum(1 for k in kw if k in t.lower())
    cov=round(100*hit/len(kw)) if kw else 0
    rows.append([f[:-4],len(w),len(s),round(len(w)/max(len(s),1),1),ls,cov])

h=["prompt type","words","sent","w/sent","bullets","keyword%"]
print("\n"+"".join("%-14s"%x for x in h))
for r in rows:print("".join("%-14s"%x for x in r))
print("\nlongest   :",max(rows,key=lambda r:r[1])[0])
print("shortest  :",min(rows,key=lambda r:r[1])[0])
if kw:print("most complete:",max(rows,key=lambda r:r[5])[0])
csv.writer(open("prompt_types.csv","w",newline="")).writerows([h]+rows)

x=[r[0] for r in rows]
plt.subplot(1,2,1);plt.bar(x,[r[1] for r in rows],color="orange");plt.title("words");plt.xticks(rotation=30)
plt.subplot(1,2,2);plt.bar(x,[r[5] for r in rows],color="green");plt.title("keyword coverage %");plt.xticks(rotation=30)
plt.tight_layout();plt.savefig("prompt_types.png");plt.show()
print("saved: prompt_types.csv and prompt_types.png")

# ================= THEORY =================
# What is it?
#  A prompt is the instruction we give to an AI. The TYPE of prompt changes the answer a lot.
# Common types:
#  Zero-shot   : just ask ("Explain photosynthesis"). No example given.
#  Instruction : ask with rules ("in 3 sentences for class 8").
#  Role-based  : tell AI who to be ("You are a teacher...").
#  Few-shot    : give 1-2 examples of the answer style first, AI copies the pattern.
#  Chain-of-thought: ask to think step by step; good for logic and maths.
# How the analysis works in our code:
#  Each reply is read from a file. We count words, sentences, average sentence length, bullet/step lines,
#  and how many of your topic keywords appear (keyword coverage = how complete the answer is).
#  Then we print a table, name the longest/shortest/most complete reply and save a csv and chart.
#  Conclusion usually: more specific prompts -> more focused, complete and well structured outputs.
