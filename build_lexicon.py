#!/usr/bin/env python3
"""Fill strongs.json "sm" (Strong's number -> original word) for every
number that ci tags in a verse, or original.json uses, but sm did not yet have.

usage: python3 build_lexicon.py <dir> strongs.json
  <dir> holds strongs-hebrew-dictionary.js and strongs-greek-dictionary.js
  from github.com/openscriptures/strongs.

Only the headword ("lemma") is taken — Strong's own 1890/1894 word, public
domain. The transliteration is NOT copied from that edition (its Unicode
transliterations are Open Scriptures' CC-BY-SA work); it is generated here in
the scheme sm already uses. Run on the existing sm entries this reproduces
97.7% of Greek and 98.5% of Hebrew transliterations exactly.
Existing sm entries are kept, except a transliteration that still contains
raw Hebrew letters (a gap in the original data), which is regenerated.
"""
import json, os, sys
import unicodedata as U
# ---------- Greek ----------
GM={'α':'a','β':'b','γ':'g','δ':'d','ε':'e','ζ':'z','η':'ē','θ':'th','ι':'i','κ':'k','λ':'l','μ':'m','ν':'n','ξ':'x','ο':'o','π':'p','ρ':'r','σ':'s','ς':'s','τ':'t','υ':'y','φ':'ph','χ':'ch','ψ':'ps','ω':'ō','ϛ':'st'}
def greek(w):
    return ' '.join(greek1(x) for x in w.split(' '))
def greek1(w):
    d=U.normalize('NFD',w.lower()); out=[]; i=0
    letters=[]  # (base, rough)
    for c in d:
        if c=='̔':
            if letters: letters[-1][1]=True
        elif U.combining(c): continue
        else: letters.append([c,False])
    s=''; n=len(letters)
    for i,(c,rough) in enumerate(letters):
        nxt=letters[i+1][0] if i+1<n else ''
        prev=letters[i-1][0] if i else ''
        if c=='γ' and nxt=='γ': t='n'
        elif c=='υ' and prev in 'αεο': t='u'
        else: t=GM.get(c,c)
        if c=='ρ' and rough: t='rh'
        s+=t
    # rough breathing on initial vowel/diphthong -> h
    if letters and any(r for _,r in letters[:2]) and letters[0][0]!='ρ': s='h'+s
    return s
# ---------- Hebrew ----------
CONS={'א':"'",'ב':('ḇ','b'),'ג':('ḡ','g'),'ד':('ḏ','d'),'ה':'h','ו':'v','ז':'z','ח':'ḥ','ט':'ṭ','י':'y','כ':('ḵ','k'),'ך':('ḵ','k'),'ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ס':'s','ע':'ʿ','פ':('p̄','p'),'ף':('p̄','p'),'ש':'š','צ':'ṣ','ץ':'ṣ','ק':'q','ר':'r','ת':('ṯ','t')}
SHIN, SIN, HOLAM = '\u05C1', '\u05C2', '\u05B9'
V={'ָ':'ā','ׇ':'o','ַ':'a','ֶ':'e','ֵ':'ē','ִ':'i','ֹ':'ō','ֺ':'ō','ֻ':'u','ֲ':'ă','ֱ':'ĕ','ֳ':'ŏ'}
def hebrew(w):
    import re
    return re.sub(r'[^ \-־]+', lambda m: hebrew1(m.group()), w).replace('־','-')
def hebrew1(w):
    w=''.join(c for c in w if not ('֑'<=c<='֯') and c not in 'ֽֿ׀׃ -־')
    units=[]
    for c in w:
        if 'א'<=c<='ת': units.append([c,[]])
        elif units: units[-1][1].append(c)   # a list in written order (a set's order changes run to run)
    out=''; n=len(units); i=0
    while i<n:
        c,m=units[i]; last=i==n-1
        dag='ּ' in m
        # matres
        if c=='ו' and m==['ֹ'] and i>0: out+='ô' if not out.endswith('ō') else ''; i+=1; continue
        if c=='ו' and m==['ּ'] and i>0 and not set(units[i-1][1])&set(V): out+='û'; i+=1; continue
        if c=='י' and not m and i>0 and out and out[-1] in 'iēe' and (last or units[i+1][0] not in 'וי' or True):
            out=out[:-1]+{'i':'î','ē':'ê','e':'ê'}[out[-1]]; i+=1; continue
        if c=='ה' and last and not dag and not m:
            if out and out[-1] in 'āeēō': out=out[:-1]+{'ā':'â','e':'ê','ē':'ê','ō':'ô'}[out[-1]]; i+=1; continue
        cons=CONS[c]
        if c=='ש':
            if SHIN not in m and SIN not in m and HOLAM in m and any(x in V and x != HOLAM for x in m):
                m = [x for x in m if x != HOLAM] + [SIN]   # a holam written where the sin dot belongs
            cons='ś' if SIN in m else 'š'
        if isinstance(cons,tuple): t=cons[1] if dag else cons[0]
        else:
            t=cons
            if dag and i>0 and c not in 'אהחער': t=t+t
        if last and c in 'חע' and '\u05B7' in m: out+='a'+t; i+=1; continue
        out+=t
        vs=[V[x] for x in m if x in V]
        if vs: out+=vs[0]
        elif 'ְ' in m:
            if i==0 or (i>0 and 'ְ' in units[i-1][1]) or dag and c not in 'בגדכפת': out+='ᵊ'
        i+=1
    return out.replace("ʿ'","ʿ")

def load(path):
    s = open(path, encoding="utf-8").read()
    return json.loads(s[s.index("{", s.index("=")):s.rindex("}") + 1])

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__.split("\n\n")[1])
    d, out = sys.argv[1], sys.argv[2]
    lex = {"H": load(f"{d}/strongs-hebrew-dictionary.js"),
           "G": load(f"{d}/strongs-greek-dictionary.js")}
    st = json.load(open(out, encoding="utf-8"))
    added = 0
    want = list(st["ci"])
    if os.path.exists("original.json"):
        want += [n for ws in json.load(open("original.json", encoding="utf-8")).values()
                 for w in ws if w[1] for n in w[1].split("+")]
    for k in dict.fromkeys(want):
        if k in st["sm"] or k not in lex[k[0]]:
            continue
        w = lex[k[0]][k]["lemma"]
        st["sm"][k] = {"w": w, "t": (hebrew if k[0] == "H" else greek)(w)}
        added += 1
    fixed = 0
    for k, v in st["sm"].items():
        if k[0] == "H" and any("\u05D0" <= c <= "\u05EA" for c in v["t"]):
            v["t"] = hebrew(v["w"]); fixed += 1
    json.dump(st, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"added {added} words to sm, repaired {fixed} transliterations; ci keys still without sm: "
          f"{sum(k not in st['sm'] for k in st['ci'])}")
