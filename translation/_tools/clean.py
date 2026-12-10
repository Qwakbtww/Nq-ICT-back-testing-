import subprocess,sys,re
P="/root/.claude/uploads/f065d6dd-19df-5a2b-945d-ef13dcec1577/081184e5-e8570714ac0a3d5213241157ec4665c1-1-710_compressed.pdf"
a,b=int(sys.argv[1]),int(sys.argv[2])
out=[]
for n in range(a,b+1):
    t=subprocess.run(["pdftotext","-f",str(n),"-l",str(n),"-layout",P,"-"],capture_output=True,text=True).stdout
    lines=[l.rstrip() for l in t.split("\n")]
    while lines and not lines[-1].strip(): lines.pop()
    if lines and re.fullmatch(r"\s*\d+\s*",lines[-1]): lines.pop()
    out.append(f"[[p.{n-1}]]")
    for l in lines:
        if not l.strip(): out.append(""); continue
        ind=len(l)-len(l.lstrip())
        out.append(("¶" if ind>=2 else "")+l.strip())
txt="\n".join(out)
# join hyphenation
txt=re.sub(r"[­-]\n(?:\[\[p\.\d+\]\]\n)?¶?(?=[а-яё])",lambda m:"" if "[[" not in m.group(0) else re.search(r"\[\[p\.\d+\]\]",m.group(0)).group(0),txt)
txt=txt.replace("­","")
paras=[];cur=""
for l in txt.split("\n"):
    if l.startswith("[[p."): cur+=" "+l+" "; continue
    if l=="" or l.startswith("¶"):
        if cur.strip(): paras.append(cur.strip())
        cur=l.lstrip("¶")
    else: cur+=" "+l
if cur.strip(): paras.append(cur.strip())
print("\n\n".join(re.sub(r"\s+"," ",p) for p in paras))
