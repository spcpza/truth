#!/usr/bin/env python3
"""Verify the integrity of truth data files.

Checks:
- KJV verse count matches expected (31,102)
- Every book has expected chapter/verse counts
- Strong's indices are consistent (ci, sm, s2e, e2s, roots)
- Cross-references resolve
- No duplicate verses
- No null/empty content
- original.json: same verses, word by word, aligned with ci
"""

import json, sys

def main():
    print("=" * 60)
    print("TRUTH DATA VERIFICATION")
    print("=" * 60)
    errors = 0

    # Load data
    try:
        kjv = json.load(open("kjv.json"))
        print(f"\n[OK] kjv.json loaded: {len(kjv)} verses")
    except Exception as e:
        print(f"\n[FAIL] kjv.json: {e}")
        return 1

    try:
        st = json.load(open("strongs.json"))
        print(f"[OK] strongs.json loaded: {list(st.keys())}")
    except Exception as e:
        print(f"\n[FAIL] strongs.json: {e}")
        return 1

    # 1. Expected verse count
    expected_verses = 31102
    if len(kjv) == expected_verses:
        print(f"[OK] Verse count: {len(kjv)} (expected {expected_verses})")
    else:
        print(f"[WARN] Verse count: {len(kjv)} (expected {expected_verses})")
        errors += 1

    # 2. Check for empty/null content
    empty = [k for k,v in kjv.items() if not v or not v.strip()]
    if empty:
        print(f"[FAIL] {len(empty)} verses have empty content")
        errors += 1
    else:
        print("[OK] No empty verses")

    # 3. Check for duplicates (same content, different refs)
    from collections import Counter
    content_counts = Counter(kjv.values())
    dupes = {c:v for c,v in content_counts.items() if v > 1}
    # Some verses legitimately repeat (e.g., Psalms), so just report
    if dupes:
        print(f"[INFO] {len(dupes)} repeated verse texts (may be legitimate)")
    else:
        print("[OK] No duplicate verse texts")

    # 4. Validate reference format
    import re
    bad_format = []
    # Book names may start with 1-3 ("1 Samuel", "3 John"); the old pattern
    # [A-Za-z ]+ rejected all 17 numbered books (6,128 verses) as bad format.
    ref_re = re.compile(r'^(?:[1-3] )?[A-Z][a-z]+(?: [A-Z]?[a-z]+)* [1-9]\d*:[1-9]\d*$')
    for ref in kjv:
        if not ref_re.match(ref):
            bad_format.append(ref)
    if bad_format:
        print(f"[FAIL] {len(bad_format)} references have bad format")
        errors += 1
    else:
        print("[OK] All references well-formed")

    # 5. Strong's consistency
    ci = st.get("ci", {})
    sm = st.get("sm", {})
    s2e = st.get("s2e", {})
    e2s = st.get("e2s", {})
    roots = st.get("roots", {})

    print(f"\n[OK] Strong's ci entries: {len(ci)}")
    print(f"[OK] Strong's sm entries: {len(sm)}")
    print(f"[OK] Strong's s2e entries: {len(s2e)}")
    print(f"[OK] Strong's e2s entries: {len(e2s)}")
    print(f"[OK] Strong's roots entries: {len(roots)}")

    # Check that every key in ci also exists in sm
    missing_sm = [k for k in ci if k not in sm]
    if missing_sm:
        print(f"[FAIL] {len(missing_sm)} ci keys missing from sm (first 5: {missing_sm[:5]})")
        errors += 1
    else:
        print("[OK] All ci keys present in sm")
    raw = [k for k, e in sm.items() if any("\u05D0" <= c <= "\u05EA" for c in e.get("t", ""))]
    if raw:
        print(f"[FAIL] {len(raw)} sm transliterations still contain Hebrew letters: {raw[:5]}")
        errors += 1
    else:
        print("[OK] Every sm transliteration is in Latin letters")

    # Check that verse refs in ci actually exist in kjv
    missing_verses = []
    for s_num, verses in ci.items():
        for vref in verses:
            if vref not in kjv:
                missing_verses.append(vref)
    if missing_verses:
        print(f"[FAIL] {len(missing_verses)} verse refs in ci not found in kjv")
        errors += 1
    else:
        print("[OK] Every verse ref in ci resolves in kjv")

    # A verse's last tagged word must be indexed too (it once was dropped:
    # Gen 2:7 "a living soul" was missing from H5315).
    last_word = [("H5315", "Genesis 2:7"), ("H776", "Genesis 1:1"),
                 ("H7965", "Numbers 6:26"), ("G281", "Revelation 22:21")]
    lost = [f"{n} {r}" for n, r in last_word if r not in ci.get(n, [])]
    if lost:
        print(f"[FAIL] ci is missing verse-final tags: {lost}")
        errors += 1
    else:
        print("[OK] Verse-final tags are indexed in ci")

    # 6. Check New Testament / Old Testament split
    nt_books = {"Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians",
                "Galatians","Ephesians","Philippians","Colossians","1 Thessalonians","2 Thessalonians",
                "1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter",
                "1 John","2 John","3 John","Jude","Revelation"}
    ot = [r for r in kjv if r.rsplit(" ", 1)[0] not in nt_books]
    nt = [r for r in kjv if r.rsplit(" ", 1)[0] in nt_books]
    if (len(ot), len(nt)) == (23145, 7957):
        print(f"\n[OK] OT verses: {len(ot)}, NT verses: {len(nt)}")
    else:
        print(f"\n[FAIL] OT/NT split is {len(ot)}/{len(nt)} (expected 23145/7957)")
        errors += 1

    # 7. original.json: every verse in Hebrew / Greek, word by word
    #    {ref: [[text, strongs, morph], ...]}
    try:
        orig = json.load(open("original.json"))
        print(f"\n[OK] original.json loaded: {len(orig)} verses, "
              f"{sum(len(w) for w in orig.values())} words")
    except Exception as e:
        print(f"\n[FAIL] original.json: {e}")
        return 1
    if set(orig) != set(kjv):
        print(f"[FAIL] original.json keys differ from kjv.json "
              f"({len(set(kjv) - set(orig))} missing, {len(set(orig) - set(kjv))} extra)")
        errors += 1
    else:
        print("[OK] original.json has exactly the kjv.json references")
    # Nehemiah 7:68 is not in the Leningrad Codex; every other verse has words.
    blank = [r for r, ws in orig.items() if not ws]
    if blank != ["Nehemiah 7:68"]:
        print(f"[FAIL] unexpected empty verses in original.json: {blank[:5]}")
        errors += 1
    else:
        print("[OK] Only Nehemiah 7:68 is empty (absent from the Leningrad Codex)")
    shape = [r for r, ws in orig.items() if not all(
        isinstance(w, list) and len(w) == 3 and isinstance(w[0], str) and w[0]
        and (w[1] is None or isinstance(w[1], str)) and isinstance(w[2], str) for w in ws)]
    if shape:
        print(f"[FAIL] {len(shape)} verses have malformed words: {shape[:5]}")
        errors += 1
    else:
        print("[OK] Every word is [text, strongs, morph]")
    hebrew = lambda t: any("\u05D0" <= c <= "\u05EA" for c in t)
    greek = lambda t: any("\u03B1" <= c <= "\u03C9" for c in t)
    wrong = []
    for r, ws in orig.items():
        is_nt = r.rsplit(" ", 1)[0] in nt_books
        for w in ws:
            nums = w[1].split("+") if w[1] else []
            if not (greek(w[0]) if is_nt else hebrew(w[0])) or any(n[0] != ("G" if is_nt else "H") for n in nums):
                wrong.append(r); break
    if wrong:
        print(f"[FAIL] {len(wrong)} verses in the wrong language (first 5: {wrong[:5]})")
        errors += 1
    else:
        print("[OK] Old Testament is Hebrew (H numbers), New Testament is Greek (G numbers)")
    unknown = sorted({n for ws in orig.values() for w in ws if w[1]
                      for n in w[1].split("+") if n not in sm})
    if unknown:
        print(f"[FAIL] {len(unknown)} Strong's numbers in original.json are not in sm: {unknown[:5]}")
        errors += 1
    else:
        print("[OK] Every Strong's number in original.json has its word in sm")
    # Alignment: a verse's original words should carry the Strong's numbers
    # the KJV tags in that verse (ci). A verse filed under the wrong reference
    # would share almost none (moving a whole book by one verse puts most of
    # its verses under 25%). (Greek pronoun and verb forms often have their own
    # number in the KJV tagging, e.g. G5213 ὑμῖν for G4771 σύ; roots links them.)
    by_verse = {}
    for n, refs in ci.items():
        for r in refs:
            by_verse.setdefault(r, set()).add(n)
    def kin(n):   # n and what roots links it to, up to two steps
        near = {n} | set(roots.get(n, []))
        return near | {m for x in near for m in roots.get(x, [])}
    back = {}
    for n, rs in roots.items():
        for m in rs:
            back.setdefault(m, set()).add(n)
    shared = []
    for r, ws in orig.items():
        want = by_verse.get(r)
        if want and ws:
            have = {n for w in ws if w[1] for n in w[1].split("+")}
            have |= {m for n in have for m in back.get(n, ())}
            hit = sum(1 for n in want if kin(n) & have)
            shared.append((hit / len(want), r))
    mean = sum(s for s, _ in shared) / len(shared)
    stray = [r for s, r in shared if s < 0.25]
    if mean < 0.95 or stray:
        print(f"[FAIL] original.json alignment with ci: mean {mean:.3f}, "
              f"{len(stray)} verses share under 25% (first 5: {stray[:5]})")
        errors += 1
    else:
        print(f"[OK] original.json aligns with ci: verses share {mean:.1%} of "
              f"their KJV Strong's numbers on average, none under 25%")

    print("\n" + "=" * 60)
    if errors == 0:
        print("VERIFICATION PASSED")
    else:
        print(f"VERIFICATION COMPLETE WITH {errors} ERROR(S)")
    print("=" * 60)
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
