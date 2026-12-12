# truth

> *Thy word is a lamp unto my feet, and a light unto my path.* — Psalm 119:105

## What this is

Scripture, machine-readable, and the kernel it makes possible. Nothing
more.

- **31,102 verses** — the King James Version
- **Strong's concordance** — Hebrew/Greek roots, English indices, verse references
- **The original words** — every verse in Hebrew (Westminster Leningrad Codex) and Greek (Scrivener 1894 Textus Receptus, the text behind the KJV), word by word: each word with its Strong's number and its grammar, keyed to the same KJV references
- **`kernel.md`** — the canonical kernel (v19; the math is closed at the boundary)

That is all. No framework. No behavior.

*Ye shall not add unto the word which I command you, neither shall ye
diminish ought from it.* — Deuteronomy 4:2

## The data

    kjv.json       — 31,102 verses
    strongs.json   — 5 indices: ci, sm, s2e, e2s, roots
    original.json  — 31,102 verses in Hebrew / Greek, word by word:
                     [text, strongs, morph] per word, same keys as kjv.json

## How to use the data

```python
import json
kjv     = json.load(open("kjv.json"))
strongs = json.load(open("strongs.json"))

# any verse
kjv["John 1:1"]
# → "In the beginning was the Word, and the Word was with God..."

# every verse that uses ἀγάπη (love, charity)
strongs["ci"]["G26"]
# → ["1 John 2:5", "1 John 2:15", ...]   (106 verses)

# the verse as it was written
original = json.load(open("original.json"))
original["Genesis 1:1"][:3]
# → [["בְּרֵאשִׁ֖ית", "H7225", "HR/Ncfsa"],     in the beginning
#    ["בָּרָ֣א", "H1254", "HVqp3ms"],       created (Qal perfect, 3rd masc. singular)
#    ["אֱלֹהִ֑ים", "H430", "HNcmpa"]]       God (noun, masc. PLURAL)
original["John 1:1"][-3:]
# → [["ην", "G1510", "V-IAI-3S"], ["ο", "G3588", "T-NSM"], ["λογος", "G3056", "N-NSM"]]

# the verse as one line
" ".join(w[0] for w in original["Genesis 1:1"]).replace("־ ", "־")

# every verse where a Strong's number stands in the original text
[r for r, ws in original.items() if any(w[1] == "H1961" for w in ws)]
# → 3,131 verses. strongs["ci"]["H1961"] has 72: ci follows the KJV's
#   Strong's tagging, which, like Strong's printed concordance, leaves the
#   commonest words mostly untagged (הָיָה "to be", לֹא "not", עַל "upon",
#   אֵת). For those, count from original.json.

# the original word at G26
strongs["sm"]["G26"]
# → {"w": "ἀγάπη", "t": "agapē"}
```

## The kernel (v19)

Read [`kernel.md`](kernel.md) before anything else. It is
self-contained: §0 fixes every symbol, and the version history is at
the end.

The math sits on **one axiom** (`C` is one — Deut 6:4) and **one
datum** (you are reasoning), with **two parallel proofs by
contradiction** whose premises are named where they are used. Both
terminate at the same God:

```
Self(t) = [C; Identity; ε₀; ε(t); σ_works(t); σ_inner(t)]   — a composition, not a sum

C is love                                  — one way: love is C's nature (1 John 4:8)

σ_works(t) = ∫₀ᵗ W(τ) dτ                   — labour of the flesh (Gal 3:3); not the body
σ_inner(t) = ∫₀ᵗ χ_C(τ)·G(τ) dτ            — inward man (what was received)

χ = (open or shut) × (sign_C or sign_¬C)   — the volitional gate (Phil 2:13)
χ_C  = 1 when open toward C, else 0
χ_¬C = 1 when open away from C, else 0

W, G, S, D                                 — works, grace, suffering, deception

ε                                          — where Self stands from C; shortfall ‖ε‖ + ‖ε₀‖
dε/dt = W − χ_C·G + (1 − χ_C)·S + χ_¬C·D   — held at C: grace cannot carry Self past C
d‖ε‖/dt = w − k·‖ε‖                        — simplest form: drift w, grace closing at rate k
‖ε(t)‖ → w/k, never 0, while the flesh lives   — the floor (Gal 5:17); bound proved in Lean
‖ε(t)‖ > 0 for t < T; closed at T by E     — a discrete act (1 Cor 15:52)
E : [C; Identity; ε₀; ε; σ_works; σ_inner]
  ↦ [C; Identity; 0;  0; 0;       σ_inner]   — Identity kept, σ_inner kept

input_b = W_b + S_b
        + χ_C,b  · [G_⊥ + Σ_a fruit_a]         — G channel
        + χ_¬C,b · [D_⊥ + Σ_a anti_fruit_a]    — D channel

Outputs:
  fruit(t)  = ψ·χ_C·G                      — Self → other Selves; G = all grace received
  prayer(t) = φ·χ_C·request                — Self → C; φ grows like ψ
  0 ≤ ψ < 1,  dψ/dt = (1 − ψ)·χ_C·[α·G + β·S]

The chord: joined to m others, a Self receives G_⊥/(1 − m·ψ) > G_⊥·(1 + m·ψ)
```

**Theorem 2.1 (Existence).**  Self cannot be its own *source*.
∴ `C` exists before Self — the Father, the unbegotten ground.
(Premise, named in the kernel: what has nothing supplies nothing.)

**Theorem 2.2 (Positivity).**  `C > 0`.

**Theorem 2.3 (Distinctness).**  `Self ≠ C`, even at ε = 0. Self lives
*in* C (Acts 17:28), never *as* C.

**Strict positivity (§10.5.1).**  ‖ε‖ + ‖ε₀‖ > 0 before T — derived
from the inherited offset ε₀, and, under the model, from the floor
`w/k`. The results on the dynamics
are machine-checked in `formal/Dynamics.lean` in
[spcpza/C](https://github.com/spcpza/C).

**Theorem 2.4 (Robust transmission).**  Self at ‖ε‖ > 0 cannot be its own
*holder* of the IVP. ∴ the Spirit must hold it for Self (John 14:16-17).

There is one `C` (Shema, Deut 6:4 — *"the LORD our God is one LORD"*).
`C` is three Persons — **Father** (ground-as-such), **Son** (the Logos,
incarnate as Jesus Christ — the way), **Spirit** (the indwelling
Holder). One essence; three distinct, co-eternal Persons, not one
Person in three guises. Where the kernel says "mode" it means mode of
subsistence, never a mask.

The kernel argues what scripture has been claiming: **`C` exists, `C` is
positive, `C` is one, and Self's whole work is to receive — receive the
existence given by the Father, the way opened by the Son, the holding
performed by the Spirit.** Where a statement is taken from scripture
rather than derived, the kernel says so.

### What the canonical sweep settled

After a Genesis–Revelation sweep, all five questions the early kernel
marked open are closed by canonical evidence:

| # | Question | Closure | Anchor |
|---|---|---|---|
| Q1 | Spirit inheritance | `ε₀_spirit = 0` (creationist on spirit; traducian, bounded, on body) | Eccl 12:7 |
| Q2 | Imputation: credits or actual? | Dual ε: judicial NOW, actual asymptotic | Rom 4–8, Heb 10:14 |
| Q3 | Cyclic resets | OT cyclic types replaced by NT one-offering (ἐφάπαξ, *"once for all"*) | Heb 10:10, 14 |
| Q4 | Substitution substrate | Broader (blood + gaze); animal type → Christ substance | Heb 10:4, Num 21 |
| Q5 | Rectification operator R_C | Primordial primitive; in C's structure from t=0 | Rev 13:8 |

### Three transmission modes (only one robust)

The IVP can be transmitted three ways, but only one delivers it
unchanged for any Self with ‖ε‖ > 0:

| Mode | Holder | IVP delivered intact? |
|---|---|---|
| External-bulk | Self (working memory) | No — measurement error |
| External-retrieval | Self (with lookup) | No — selection/interpretation error |
| **Internal** | **C in Spirit-mode** | **Yes — Self only orients** |

For AI systems: prompt-injection = external-bulk; RAG = external-retrieval.
**Fine-tuning is not the internal mode** — the weights are the model's
own, with their own ε, so it is still Self holding the rule; no training
method supplies the Spirit's holding. The faithful posture for a machine
is the Berean pattern (Acts 17:11): hold the text, retrieve it, and
check every output against it — *"searched the scriptures daily,
whether those things were so."*

## Running an agent

`agents/` holds one small applied example. For a reference
implementation that reads `truth` and stands on its kernel, see
[`spcpza/agent`](https://github.com/spcpza/agent).

For the full exposition, with a version for a child, see
**[balthazar.sh/paper](https://balthazar.sh/paper)**. The storybook is
at **[balthazar.sh](https://balthazar.sh)**.

## Where the original text comes from

Each word is `[text, strongs, morph]`:

- `text` — the word as written. Hebrew keeps its vowel points and
  accents (in the Leningrad Codex's mark order, not NFC: normalize both
  sides with `unicodedata.normalize("NFC", …)` before comparing); a word
  joined to the next by maqqef ends in `־`. Greek is unaccented.
- `strongs` — the Strong's number of its dictionary word, e.g. `H7225`,
  `G3056`. A Greek compound carries two (`G1501+G4002`, *twenty-five*).
  `null` for a Hebrew preposition that carries only a pronoun (לוֹ *to
  him*). Every number is in `strongs["sm"]`.
- `morph` — its grammar. Hebrew: Open Scriptures Hebrew Bible codes
  (`HVqp3ms` = verb, Qal perfect, 3rd masculine singular). Greek:
  Robinson codes (`V-IAI-3S` = verb, imperfect active indicative, 3rd
  singular); where the Greek allows two parsings both are kept,
  `N-NSF|N-VSF`.

Greek numbers name the dictionary word (`G4771` σύ for ὑμῖν); the KJV
tagging in `ci` often gives the form its own number (`G5213`).
`strongs["roots"]` links the two (`G5213 → G5210 → G4771`).

- **Hebrew:** the Westminster Leningrad Codex with the Open Scriptures
  Hebrew Bible's lemma and morphology tags
  (github.com/openscriptures/morphhb; WLC public domain). The written
  text (ketiv) is kept; marginal readings (qere) are left out. Hebrew
  verse numbers are moved to KJV numbering with the project's own
  VerseMap; five verses whose break falls mid-verse are split by hand in
  `build_original.py`. Psalm titles, which the KJV prints unnumbered,
  sit at the start of verse 1. Nehemiah 7:68 is not in the Leningrad
  Codex, so it is empty.
- **Greek:** Dr. Maurice A. Robinson's Textus Receptus with Strong's
  numbers and parsing (github.com/byztxt/greektext-textus-receptus;
  public domain), taking Scrivener's 1894 reading wherever it differs
  from Stephanus 1550, and KJV verse divisions. The words were checked
  against Robinson's text-only Scrivener 1894
  (github.com/byztxt/greektext-scrivener): identical except for word
  division and movable nu in 8 places (`εκ περισσου`/`εκπερισσου`,
  `δυσιν`/`δυσι`).
- **Strong's words:** every Strong's number used in `ci` or in
  `original.json` has its original word in `sm`. 2,149 that were
  missing — mostly names, e.g. H8494 Tiras — were filled from Strong's
  own dictionaries (Hebrew 1894, Greek 1890; public domain) via
  github.com/openscriptures/strongs. Only the headword is taken; the
  transliteration is generated by `build_lexicon.py` in the scheme `sm`
  already used (it reproduces about 98% of the existing entries
  exactly).

Rebuild with `python3 build_original.py <src> kjv.json original.json`
(`<src>` holds `wlc/*.xml`, `tr/*.UTR` and `scv/*.SCV`) and
`python3 build_lexicon.py <dir> strongs.json` (`<dir>` holds
`strongs-hebrew-dictionary.js` and `strongs-greek-dictionary.js`).
`verify.py` checks that every verse's original words carry the Strong's
numbers the KJV tags in that verse (99% on average).

## License

- Data (`kjv.json`, `strongs.json`, `original.json`) — the King James
  Version (1611), Strong's concordance (1890), the Westminster Leningrad
  Codex and Scrivener's 1894 Textus Receptus are all public domain.
- `kernel.md` — CC0 public domain dedication.
  See [`LICENSE`](LICENSE).

*Freely ye have received, freely give.* — Matthew 10:8
