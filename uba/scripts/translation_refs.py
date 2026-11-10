import json,re,html,difflib,sys
from pathlib import Path
D=Path(sys.argv[1])
old=(D/'bundle-plan.html').read_text()
es=old[old.index('id="version-es"'):old.index('id="version-en"')]; en=old[old.index('id="version-en"'):]
pl=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x))).strip()
def bl(part):
    o=[]
    for m in re.finditer(r'<section id="(?:es|en)-([^"]+)"[^>]*>(.*?)</section>',part,re.S):
        o+= [pl(b) for b in re.findall(r'<(?:p|h3|li|td|th)\b[^>]*>(.*?)</(?:p|h3|li|td|th)>',m[2],re.S)]
    return o
E,N=bl(es),bl(en)
todo=json.load(open(D/'todo.json'))
out=[]
for i,t in enumerate(todo):
    p=pl(t); best=max(range(len(E)),key=lambda k: difflib.SequenceMatcher(None,p,E[k]).ratio() if abs(len(E[k])-len(p))<len(p) else 0)
    r=difflib.SequenceMatcher(None,p,E[best]).ratio()
    out.append(f"### {i}\nES: {t}\n" + (f"REF({r:.2f}) ES: {E[best]}\nREF EN: {N[best]}\n" if r>0.5 else ""))
(D/'todo-refs.md').write_text('\n'.join(out)); print(len(out))
