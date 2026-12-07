# pip install matplotlib
# HOW TO USE: just run. 5 prompts (basic -> improved) are built in; to use your own, put them in prompts.txt (one per line).
# Code scores how well each prompt is built. Works offline.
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

ps=[l.strip() for l in open("prompts.txt",encoding="utf8") if l.strip()] if os.path.exists("prompts.txt") else [
 "Write about dogs.",
 "You are a veterinarian. Write about dogs.",
 "You are a veterinarian. Write about dogs for first-time pet owners.",
 "You are a veterinarian. Write about dogs for first-time pet owners in 5 bullet points, under 80 words.",
 "You are a veterinarian. Think step by step, then write 5 bullet points, under 80 words, on dog care for first-time pet owners in a simple friendly tone. Example: Feed twice a day at fixed times.",
]   # <-- or put your own prompts in prompts.txt (one per line)
print("PROMPTS (ask each to an AI; optionally save replies in folder pe_out as p1.txt, p2.txt ...):\n")
for i,p in enumerate(ps,1):print("P%d: %s\n"%(i,p))

# checklist of things a good prompt has
ck={
 "role":r"you are|act as|as a[n]? ",
 "audience":r"for (a |an )?(beginner|student|kid|child|expert|manager|first|class)|audience|target",
 "task":r"\b(write|explain|list|summari[sz]e|compare|describe|create|generate|give)\b",
 "format":r"bullet|table|points|paragraph|json|steps|numbered|email|essay",
 "length":r"\b\d+\s*(words|sentences|points|lines|bullets)|under \d+|exactly \d+|brief|short",
 "example":r"example|for instance|e\.g\.|like this",
 "reasoning":r"step by step|think|reason",
 "tone":r"formal|simple|friendly|professional|casual|polite|layman",
}
rows=[]
for i,p in enumerate(ps,1):
    f=[k for k,v in ck.items() if re.search(v,p,re.I)]
    rf="pe_out/p%d.txt"%i   # optional: AI reply for this prompt
    rw=len(open(rf,encoding="utf8").read().split()) if os.path.exists(rf) else "-"
    rows.append(["P%d"%i,len(p.split()),len(f),", ".join(f),rw,p[:40]])
h=["id","words","score/8","elements found","reply words","prompt (start)"]
print("\n"+"%-5s%-7s%-9s%-62s%-13s%s"%tuple(h))
for r in rows:print("%-5s%-7s%-9s%-62s%-13s%s"%tuple(r))
print("\nimprovement: P1 %d/8 -> P%d %d/8"%(rows[0][2],len(rows),rows[-1][2]))
print("best prompt:",max(rows,key=lambda r:r[2])[0])
missing=[k for k in ck if k not in rows[-1][3]]
if missing:print("last prompt can still add:",", ".join(missing))
csv.writer(open("prompt_scores.csv","w",newline="")).writerows([h]+rows)

plt.bar([r[0] for r in rows],[r[2] for r in rows],color="purple")
plt.ylim(0,8);plt.ylabel("prompt score /8");plt.title("Prompt quality")
plt.savefig("prompt_scores.png");plt.show()
print("saved: prompt_scores.csv and prompt_scores.png")

# ================= THEORY =================
# What is it?
#  Prompt engineering = writing the input to an AI in a smart way to get better output.
#  Same AI, bad prompt -> vague answer. Good prompt -> useful answer. Like giving clear instructions to a new employee.
# Main techniques:
#  Role      : "You are a veterinarian..."            -> right knowledge and tone
#  Context   : who is it for, why                     -> right level of detail
#  Format    : "5 bullet points", "a table"           -> answer is easy to use
#  Constraint: "under 80 words"                       -> controls length
#  Example   : show one sample answer (few-shot)      -> AI copies the style
#  Step by step: "think step by step"                 -> better for logic/maths
# How our code works:
#  It reads each prompt and checks with regular expressions (pattern search) whether it contains these
#  8 elements. Score = how many are present (out of 8). It prints the table, shows how much the
#  prompt improved from first to last, tells what is still missing and saves a bar chart.
#  Then you paste the AI reply for each prompt in your report and show the quality gets better.
