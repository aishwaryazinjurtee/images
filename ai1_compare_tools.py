# pip install matplotlib
# HOW TO USE: run once -> it shows the prompt. Ask the SAME prompt to every tool (ChatGPT, Gemini, Claude...),
# save each reply in folder "tools_out" as chatgpt.txt, gemini.txt ... then run again. Works offline after that.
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

prompt="Write a 50-word introduction to Artificial Intelligence for a first-year student."   # <-- change if your college gives its own prompt
print("PROMPT (copy this and ask every AI tool):\n"+prompt+"\n")
fol="tools_out"
if not os.path.exists(fol):
    os.mkdir(fol)
    print("folder",fol,"created. Save each tool's reply as a txt in it (name = tool, e.g. chatgpt.txt) and run again.");exit()
fs=[f for f in os.listdir(fol) if f.endswith(".txt")]
if not fs:
    print("no tool replies found in",fol);exit()

def ask(q):
    try:
        v=input(q)
        return int(v) if v.strip() else 7
    except (EOFError,ValueError):
        return 7

def syl(w):   # rough syllable count
    return max(1,len(re.findall(r"[aeiouy]+",w.lower())))

rows=[]
for f in sorted(fs):
    t=open(fol+"/"+f,encoding="utf8").read()
    w=re.findall(r"[A-Za-z']+",t)
    s=[x for x in re.split(r"[.!?]+",t) if x.strip()]
    nw,ns=len(w),max(len(s),1)
    fre=206.835-1.015*nw/ns-84.6*sum(syl(x) for x in w)/max(nw,1)   # Flesch reading ease
    uq=len(set(x.lower() for x in w))/max(nw,1)
    print("--",f[:-4].upper())
    acc=ask("  accuracy (1-10, enter=7): ");cl=ask("  clarity (1-10, enter=7): ");cr=ask("  creativity (1-10, enter=7): ")
    rows.append([f[:-4],nw,ns,round(nw/ns,1),round(fre,1),round(uq,2),acc,cl,cr,round((acc+cl+cr)/3,2)])

h=["tool","words","sent","w/sent","readability","unique","acc","clarity","creat","avg"]
print("\n"+"".join("%-12s"%x for x in h))
for r in rows:print("".join("%-12s"%x for x in r))
b=max(rows,key=lambda r:r[-1])
print("\nbest tool:",b[0],"avg",b[-1])
csv.writer(open("compare_tools.csv","w",newline="")).writerows([h]+rows)

plt.bar([r[0] for r in rows],[r[-1] for r in rows],color="steelblue")
plt.ylabel("avg rating /10");plt.title("Tool comparison");plt.ylim(0,10)
plt.savefig("compare_tools.png");plt.show()
print("saved: compare_tools.csv and compare_tools.png")

# ================= THEORY =================
# What is it?
#  Generative AI tools (ChatGPT, Gemini, Claude...) are programs trained on huge text data that can write
#  text, answer questions, summarise, etc. Different tools give different answers to the same prompt,
#  so we compare them.
# How the comparison works in our code:
#  1. Same prompt is given to each tool and its reply is saved in a txt file (offline, no API needed).
#  2. Code measures the text itself: word count, sentence count, average sentence length,
#     readability (Flesch score: higher = easier to read) and unique-word ratio (variety of words).
#  3. Things a program cannot judge (accuracy, clarity, creativity) are rated by YOU from 1 to 10.
#  4. Code averages the ratings, prints a table, names the best tool and saves a csv + bar chart.
# Compare on: accuracy, clarity, creativity, tone, speed, length control, hallucination (made up facts).
