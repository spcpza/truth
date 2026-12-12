#!/usr/bin/env python3
"""Build original.json: every KJV verse in its original language, word by word.

Each verse is a list of words, each word [text, strongs, morph]:
  text    the word as written (Hebrew pointed and accented; Greek unaccented)
  strongs the Strong's number of its lexical word ("H7225", "G3056"); a Greek
          compound joins two ("G1501+G4002", twenty-five); null for a Hebrew
          preposition carrying only a pronoun suffix (לוֹ "to him")
  morph   its grammar code (Hebrew: OSHB morphology; Greek: Robinson codes;
          where the Greek allows two parsings both are kept, "N-NSF|N-VSF")

usage: python3 build_original.py <src> kjv.json original.json
  <src>/wlc/*.xml   Westminster Leningrad Codex, github.com/openscriptures/morphhb
  <src>/tr/*.UTR    Textus Receptus, parsed, github.com/byztxt/greektext-textus-receptus
  <src>/scv/*.SCV   Scrivener 1894 text only, github.com/byztxt/greektext-scrivener
                    (used only to check the Greek words against)
"""
import sys, re, json, glob, os, collections
import xml.etree.ElementTree as ET
if len(sys.argv) != 4:
    sys.exit(__doc__.split("\n\n", 1)[1])
SRC, KJV, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
kjv = json.load(open(KJV))
NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
OSIS = dict(Gen='Genesis',Exod='Exodus',Lev='Leviticus',Num='Numbers',Deut='Deuteronomy',Josh='Joshua',Judg='Judges',Ruth='Ruth',
 **{'1Sam':'1 Samuel','2Sam':'2 Samuel','1Kgs':'1 Kings','2Kgs':'2 Kings','1Chr':'1 Chronicles','2Chr':'2 Chronicles'},
 Ezra='Ezra',Neh='Nehemiah',Esth='Esther',Job='Job',Ps='Psalms',Prov='Proverbs',Eccl='Ecclesiastes',Song='Song of Solomon',
 Isa='Isaiah',Jer='Jeremiah',Lam='Lamentations',Ezek='Ezekiel',Dan='Daniel',Hos='Hosea',Joel='Joel',Amos='Amos',Obad='Obadiah',
 Jonah='Jonah',Mic='Micah',Nah='Nahum',Hab='Habakkuk',Zeph='Zephaniah',Hag='Haggai',Zech='Zechariah',Mal='Malachi')
def ref(osis):
    b,c,v = osis.split('.'); return f'{OSIS[b]} {c}:{v}'

# ---------------- Hebrew ----------------
vm = {}
for el in ET.parse(f'{SRC}/wlc/VerseMap.xml').getroot().iter():
    if el.get('wlc'): vm[el.get('wlc').split('!')[0]] = (el.get('kjv').split('!')[0], el.get('type'))
# WLC verses that straddle a KJV verse break: (index of the first word of the
# second part, KJV verse of the first part, KJV verse of the second part)
SPLIT = {'1Kgs.18.34':(10,'1Kgs.18.33','1Kgs.18.34'), '1Kgs.20.3':(6,'1Kgs.20.2','1Kgs.20.3'),
         '1Kgs.22.21':(8,'1Kgs.22.21','1Kgs.22.22'), 'Isa.63.19':(9,'Isa.63.19','Isa.64.1'), 'Ps.13.6':(6,'Ps.13.5','Ps.13.6')}
def hstrong(lemma):
    nums = re.findall(r'\d+', lemma or '')
    return f'H{int(nums[-1])}' if nums else None
heb = collections.defaultdict(list); partial = []
def put(key, words, before=False):
    heb[key] = words + heb[key] if before else heb[key] + words
for f in sorted(glob.glob(f'{SRC}/wlc/*.xml')):
    if f.endswith('VerseMap.xml'): continue
    for verse in ET.parse(f).getroot().iter(NS+'verse'):
        osis = verse.get('osisID'); words = []
        for child in verse:                   # direct children only: <note> holds the qere, so the ketiv is kept
            if child.tag == NS+'w':
                words.append([child.text.replace('/', ''), hstrong(child.get('lemma')), child.get('morph')])
            elif child.tag == NS+'seg' and child.get('type') == 'x-maqqef' and words:
                words[-1][0] += '־'
        if osis in SPLIT:
            at, first, second = SPLIT[osis]
            put(ref(first), words[:at]); put(ref(second), words[at:], before=True)
            continue
        k, t = vm.get(osis, (osis, 'same'))
        if t == 'partial': partial.append((osis, k))
        put(ref(k), words)

# ---------------- Greek ----------------
BOOK = {'MT':'Matthew','MR':'Mark','LU':'Luke','JOH':'John','AC':'Acts','RO':'Romans','1CO':'1 Corinthians','2CO':'2 Corinthians',
 'GA':'Galatians','EPH':'Ephesians','PHP':'Philippians','COL':'Colossians','1TH':'1 Thessalonians','2TH':'2 Thessalonians',
 '1TI':'1 Timothy','2TI':'2 Timothy','TIT':'Titus','PHM':'Philemon','HEB':'Hebrews','JAS':'James','1PE':'1 Peter','2PE':'2 Peter',
 '1JO':'1 John','2JO':'2 John','3JO':'3 John','JUDE':'Jude','RE':'Revelation'}
TR  = dict(zip('abgdezhqiklmnxoprsvtufcyw', 'αβγδεζηθικλμνξοπρσςτυφχψω'))   # parsed TR: q=θ, y=ψ
SCV = dict(zip('abgdezhyiklmnxoprsvtufcqw', 'αβγδεζηθικλμνξοπρσςτυφχψω'))   # Scrivener text-only: y=θ, q=ψ
def greek(t, table):
    bad = set(t) - set(table)
    if bad: raise SystemExit(f'unexpected characters {bad} in {t!r}')
    return ''.join(table[c] for c in t)
grk = {}
for code, book in BOOK.items():
    raw = open(f'{SRC}/tr/{code}.UTR', encoding='latin-1').read()
    raw = re.sub(r'\(\d+:\d+\)', ' ', raw)                    # alternate verse numbers
    raw = re.sub(r'\|([^|]*)\|([^|]*)\|', r'\2', raw)          # | Stephanus 1550 | Scrivener 1894 | -> Scrivener
    for m in re.finditer(r'(?:^|\s)(\d+):(\d+)\s+(.*?)(?=\s\d+:\d+\s|\Z)', raw, re.S):
        c, v, t = m.groups(); words = []
        # a word, then one or more "strongs [tense-number] {parse}" groups (two groups = two possible parsings)
        for w, groups in re.findall(r'([a-z]+)((?:(?:\s+\d+)+\s+\{[^}]+\})+)', t):
            parses = re.findall(r'((?:\s+\d+)+)\s+\{([^}]+)\}', groups)
            nums = list(dict.fromkeys(f'G{int(n.split()[0])}' for n, _ in parses if int(n.split()[0])))   # 0 = untagged
            words.append([greek(w, TR), '+'.join(nums) or None, '|'.join(dict.fromkeys(p for _, p in parses))])
        leftover = re.sub(r'([a-z]+)((?:(?:\s+\d+)+\s+\{[^}]+\})+)', ' ', t).split()
        if leftover: raise SystemExit(f'unparsed text in {book} {c}:{v}: {leftover[:5]}')
        grk[f'{book} {c}:{v}'] = words
# check: the tagged words must be Scrivener's words, verse by verse
diff = []
for code, book in BOOK.items():
    raw = re.sub(r'\[[^\]]*\]', ' ', open(f'{SRC}/scv/{code}.SCV', encoding='latin-1').read())
    for m in re.finditer(r'(\d+):(\d+)\s+(.*?)(?=\s\d+:\d+\s|\Z)', raw, re.S):
        r = f'{book} {m.group(1)}:{m.group(2)}'
        if [greek(w, SCV) for w in m.group(3).split()] != [w[0] for w in grk.get(r, [])]: diff.append(r)
print('Greek verses differing from Scrivener text-only:', len(diff), diff[:10])

# ---------------- write ----------------
OTB = set(OSIS.values())
kot = [r for r in kjv if r.rsplit(' ', 1)[0] in OTB]; knt = [r for r in kjv if r.rsplit(' ', 1)[0] not in OTB]
print('OT: kjv', len(kot), 'heb', len(heb), 'missing', [r for r in kot if r not in heb][:10], 'extra', [r for r in heb if r not in kjv][:10])
print('NT: kjv', len(knt), 'grk', len(grk), 'missing', [r for r in knt if r not in grk][:10], 'extra', [r for r in grk if r not in kjv][:10])
print('partial maps:', partial)
out = {r: heb.get(r) or grk.get(r) or [] for r in kjv}
with open(OUT, 'w', encoding='utf-8') as f:     # one verse per line, so git diffs stay readable
    f.write('{\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) + ':' + json.dumps(w, ensure_ascii=False, separators=(',', ':'))
                              for r, w in out.items()) + '\n}\n')
print('wrote', OUT, os.path.getsize(OUT)//1024, 'KB')
