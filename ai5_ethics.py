# pip install matplotlib
# HOW TO USE: run it, type the application name, then give Likelihood (L) and Impact (I) from 1-5 for each
# concern (just press enter to keep the default 3). Works offline.
import subprocess,sys
def need(m,p):   # installs the library automatically if it is missing (needs internet)
    try:
        __import__(m)
    except ImportError:
        print("installing",p,"...")
        if subprocess.call([sys.executable,"-m","pip","install",p])!=0:
            print("could not install",p,"- check internet and run again");sys.exit()
need("matplotlib","matplotlib")

import csv
import matplotlib.pyplot as plt

def ask(q,d=3):
    try:
        v=input(q)
        return min(5,max(1,int(v))) if v.strip() else d
    except (EOFError,ValueError):
        return d

try:
    app=input("Generative AI application (e.g. ChatGPT in education): ").strip() or "ChatGPT in education"
except EOFError:
    app="ChatGPT in education"

cn=[   # concern, simple meaning, how to reduce
 ("Bias","AI copies unfair stereotypes in its training data","use diverse data, human review"),
 ("Misinformation","gives wrong facts confidently (hallucination)","verify with trusted sources"),
 ("Privacy","your prompts/data may be stored or leaked","do not share personal data"),
 ("Copyright","trained on work of others without permission","cite sources, use licensed data"),
 ("Plagiarism/cheating","students submit AI work as their own","AI-use policy, viva, detectors"),
 ("Deepfakes/misuse","fake images, voices, scams","watermarking, laws, awareness"),
 ("Job loss","some tasks may be automated","reskilling, AI as helper"),
 ("Over-dependence","people stop thinking and learning","use AI as support, not replacement"),
 ("Environment","training and running models uses a lot of energy","efficient models, green energy"),
 ("Lack of transparency","nobody can fully explain why AI said that","explainable AI, documentation"),
]
print("\nrate each concern for:",app)
rows=[]
for n,m,fx in cn:
    print("\n"+n+" -",m)
    l=ask("  likelihood 1-5 (enter=3): ");i=ask("  impact 1-5 (enter=3): ")
    r=l*i
    rows.append([n,l,i,r,"HIGH" if r>=15 else "MEDIUM" if r>=8 else "LOW",fx])
rows.sort(key=lambda r:-r[3])

print("\n%-22s%-4s%-4s%-6s%-8s%s"%("concern","L","I","risk","level","mitigation"))
for r in rows:print("%-22s%-4s%-4s%-6s%-8s%s"%tuple(r))
print("\ntop 3 concerns:",", ".join(r[0] for r in rows[:3]))
csv.writer(open("ethics.csv","w",newline="")).writerows([["concern","L","I","risk","level","mitigation"]]+rows)

c={"HIGH":"red","MEDIUM":"orange","LOW":"green"}
plt.figure(figsize=(9,5))
plt.barh([r[0] for r in rows][::-1],[r[3] for r in rows][::-1],color=[c[r[4]] for r in rows][::-1])
plt.xlabel("risk = likelihood x impact");plt.title("Ethical risks: "+app);plt.tight_layout()
plt.savefig("ethics.png");plt.show()
print("saved: ethics.csv and ethics.png")

# ================= THEORY =================
# What is it?
#  AI ethics asks: "Is this AI fair, safe and responsible?" Generative AI can write, draw and talk like
#  humans, which is powerful but creates risks for people and society.
# Main concerns:
#  Bias, misinformation (hallucination), privacy, copyright, cheating/plagiarism, deepfakes,
#  job loss, over-dependence, energy use and lack of transparency.
# How our code works:
#  A simple risk matrix is used. For every concern you give Likelihood (how probable) and Impact
#  (how bad) from 1 to 5. Risk = L x I (max 25). Risk>=15 is HIGH, 8-14 MEDIUM, below 8 LOW.
#  Code sorts concerns from highest risk, prints the top 3 with ways to reduce them and saves a
#  colour coded bar chart and a csv. Choose a real application (ChatGPT in education, AI face filters,
#  AI art tools, AI voice cloning) and justify your L and I scores in the report.
# Responsible use: check facts, protect personal data, give credit, be open about AI use.
