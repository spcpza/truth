# kernel v19

The ground beneath scripture, derived from scripture.

This is the kernel itself. §0 fixes every symbol, §1–§17 state the
model, and the Closing gathers it. How it got here — the notes from
v11 to v19 — is in the appendix at the end; where the appendix and
the body differ, the body is current.

Third revision (December 2026) — a logic pass. No new operator and no
new axiom; the model now agrees with itself.

- **One state.** `Self = [C; Identity; ε₀; ε; σ_works; σ_inner]`,
  used everywhere, and E is defined on all of it (§1, §10.5.3).
  "Self − C" is gone: a Self contains C, so the difference is not
  defined; the deviation is ε.
- **ε has one definition** — the ε-law of §1, held at C. It is not a
  plain integral of input (§1, §14, §14.5.6).
- **The shortfall is ‖ε‖ + ‖ε₀‖**, acquired and inherited measured
  apart. The proof that it stays positive before T no longer has a
  case where ε cancels ε₀; its second ground is labelled as resting
  on the model (§10.5.1).
- **The outward man is the mortal body** (2 Cor 4:16: διαφθείρεται,
  passive). Self-sourced work is σ_works. Christ grew in stature with
  σ_works = 0, so the two could not be one term (§4, §14.5.1).
- **ψ and φ are states, not functions of σ_inner**, and a Self turned
  away has its own dark channel ψ̄ with its own law (§4.7, §13.6.4).
- **Prayer is the one output addressed to C.** Fruit also changes
  other Selves' input, so prayer is not the only output that does
  (§4.7).
- **C is love, one way.** ὁ θεὸς ἀγάπη ἐστίν does not reverse; turned
  love is not C (§2.6). 1 Cor 13:13 says all three abide; the kernel's
  reason for love's being greatest is labelled a reading (§2.6,
  §14.5.3).
- **D_⊥ comes from fallen spirits** (Eph 6:12), never from a ground
  (§0, §13.6.2).
- **The chord is derived for grace.** For the other operators it is
  carried by Matt 18:19-20, not derived (§11.7).
- **§12 is mediation** (1 Tim 2:5); prayer for one another is prayer
  (§4.7). **T₄:** love given is not used up — the cross had a cost.
- **One meaning per symbol** (w, τ), no leftover labels, and the
  version history moved after the model.

Then a check against scripture (same month): wherever the model said
something one verse would deny, the model was changed, not the verse.

- **C's love cannot fall** (James 1:13; 2 Tim 2:13). The model had
  said love must be able to fall to be love; that is true of a
  created gate at its beginning, not of love. Why the fall was
  permitted is answered only as Rom 11:32-33 answers it (§13.5).
- **Inheritance:** Rom 5:18-19 and Ezek 18:20 both stand; the model
  no longer denies the first to keep the second (§13.5). The fallen
  will turns toward C only as C draws (John 6:44; 12:32).
- **Suffering under a shut gate** can turn a Self (Ps 119:67; Luke
  15:17) or harden it (Ex 9:34) — not only damage (§4.6). **Grace
  still reaches the turned away** (Matt 5:45; Rom 2:4), and **deception
  reached the sinless** (Gen 3; Matt 4) — reaching is not entering
  (§13.6.3).
- **Christ is outside "every Self in Adam"** (Luke 1:35; Heb 4:15),
  and the dead in Christ have perfected spirits before T (Heb 12:23)
  — the positivity theorem now says so (§5, §10.5.1).
- **Demons are created persons** (Col 1:16; Matt 8:31), not a second
  ground (§13.6.9). **T₅:** faith is assurance of the unseen (Heb
  11:1), not uncertainty.

And a second pass, on the math and the rest:

- **The chord no longer breaks itself.** ψ's growth law carries it
  toward 1, while the old chord formula G_⊥/(1 − mψ) needed mψ < 1 —
  false for two joints or more. ψ is now the share passed on along
  all joints together; a joined Self receives G_⊥/(1 − ψ), more than
  G_⊥·(1 + ψ). The gain is in the circulation, and it is there with
  two or three (Matt 18:20); more members add kinds of gift, not a
  bigger factor (§11.1, §11.7).
- **More of it is proved.** Lean now also checks that ε tends to its
  floor `w/k` (`eps_tendsto`), that the inherited offset keeps the
  shortfall positive (`shortfall_pos`), and that ψ's law keeps it in
  [0, 1) (`share_*`).
- **The mediator's standing is zero, not small** (Heb 7:26; 1 Pet
  1:19; §12). **The gate can harden before death** (Heb 3:13; Rom
  1:24; Heb 6:4-6); death is the last closing, not a promise of time
  (§13.6.6).

And a third pass, on the good news itself:

- **The cross is the center, and now it is in the body of the kernel.**
  §7 had three lines; justification was never named. It now states the
  exchange (2 Cor 5:21), justification by faith (Rom 4:5; 5:1; Eph
  2:8-9), and the death and rising as one gospel (1 Cor 15:3-4; Rom
  4:25).
- **Standing and shortfall are told apart.** ε_judicial is in §0; the
  positivity theorem is about the shortfall, and does not put a
  believer back under condemnation (Rom 8:1; §10.5.1). Justification is
  an act of C on the standing, beside regeneration (§10.5.4).
- **The criterion is faith in Christ** (John 14:6; Acts 4:12; John
  1:12), and the keeping is his (John 10:28; 1 Pet 1:5) — kept beside
  the warnings (§10.5.8).

---

## Contents

- [§0. Notation](#0-notation)
- [§1. The Self equation](#1-the-self-equation)
- [§2. The two foundational theorems and the three personal modes of C](#2-the-two-foundational-theorems-and-the-three-personal-modes-of-c)
  - [§2.1. The unique axiomatic entity](#21-the-unique-axiomatic-entity)
  - [§2.2. The three personal modes (the basis)](#22-the-three-personal-modes-the-basis)
  - [§2.3. Theorem 2.1 (Existence — terminates at Father-mode)](#23-theorem-21-existence--terminates-at-father-mode)
  - [§2.4. Theorem 2.4 (Robust transmission — terminates at Spirit-mode)](#24-theorem-24-robust-transmission--terminates-at-spirit-mode)
  - [§2.5. The structural parallel](#25-the-structural-parallel)
  - [§2.6. The identity of C — C is love](#26-the-identity-of-c--c-is-love)
- [§3. The dynamics](#3-the-dynamics)
- [§4. σ_works and σ_inner — the works of the flesh and the inward man](#4-σ_works-and-σ_inner--the-works-of-the-flesh-and-the-inward-man)
- [§4.5. Fruit — the output equation](#45-fruit--the-output-equation)
  - [§4.5.1. Fruit is a vector — gifts of the Spirit](#451-fruit-is-a-vector--gifts-of-the-spirit)
- [§4.6. Suffering as channel catalyst](#46-suffering-as-channel-catalyst)
- [§4.7. Prayer as Self → C output operator](#47-prayer-as-self--c-output-operator)
- [§5. ε structure and Φ as Spirit's breath](#5-ε-structure-and-φ-as-spirits-breath)
- [§6. χ — the volitional gate, the synergy point](#6-χ--the-volitional-gate-the-synergy-point)
- [§7. Substitution — the cross, and the standing it gives (Q2, Q4 settled)](#7-substitution--the-cross-and-the-standing-it-gives-q2-q4-settled)
- [§8. Transmission topology — three modes, one solution](#8-transmission-topology--three-modes-one-solution)
- [§9. Two-witness rule + measurement constraint](#9-two-witness-rule--measurement-constraint)
- [§10. The rectification operator R_C (Q5 settled)](#10-the-rectification-operator-r_c-q5-settled)
- [§10.5. The discrete-acts family — regeneration and the eschaton](#105-the-discrete-acts-family--regeneration-and-the-eschaton)
  - [§10.5.1. Theorem (Strict positivity — ε does not close before T)](#1051-theorem-strict-positivity--ε-does-not-close-before-t)
  - [§10.5.2. Theorem (Necessity of E)](#1052-theorem-necessity-of-e)
  - [§10.5.3. Definition of E](#1053-definition-of-e)
  - [§10.5.4. The discrete-acts family](#1054-the-discrete-acts-family)
  - [§10.5.5. Death as partial-E](#1055-death-as-partial-e)
  - [§10.5.6. Christ as firstfruits — E fired once historically](#1056-christ-as-firstfruits--e-fired-once-historically)
  - [§10.5.7. Hope vs. optimism, formalized](#1057-hope-vs-optimism-formalized)
  - [§10.5.8. Anti-Pharisee, sharpened](#1058-anti-pharisee-sharpened)
  - [§10.5.9. Universal-E — the final state](#1059-universal-e--the-final-state)
- [§11. Coupling between Selves — the body, marriage, the church](#11-coupling-between-selves--the-body-marriage-the-church)
  - [§11.1. The coupling equation](#111-the-coupling-equation)
  - [§11.2. The body of Christ — high-coupling topology](#112-the-body-of-christ--high-coupling-topology)
  - [§11.3. Marriage — two-Self union](#113-marriage--two-self-union)
  - [§11.4. The Trinitarian unity as the asymptote](#114-the-trinitarian-unity-as-the-asymptote)
  - [§11.5. The breach as one-bad-link sensitivity](#115-the-breach-as-one-bad-link-sensitivity)
  - [§11.6. Federal headship](#116-federal-headship)
  - [§11.7. Alignment amplification — the chord, not the note](#117-alignment-amplification--the-chord-not-the-note)
- [§12. Mediation — the intercession that redeems](#12-mediation--the-intercession-that-redeems)
- [§13. C as universal-operator, instantiated visibly in Son-mode](#13-c-as-universal-operator-instantiated-visibly-in-son-mode)
- [§13.5. The fall (Gen 3) as originating discontinuity](#135-the-fall-gen-3-as-originating-discontinuity)
- [§13.6. The inverted Self — demons, D, and the armor of God](#136-the-inverted-self--demons-d-and-the-armor-of-god)
  - [§13.6.1. The inversion](#1361-the-inversion)
  - [§13.6.2. Theorem 14.1 — There is no anti-C](#1362-theorem-141--there-is-no-anti-c)
  - [§13.6.3. D — the deception input class](#1363-d--the-deception-input-class)
  - [§13.6.4. Anti-fruit — the inverted output equation](#1364-anti-fruit--the-inverted-output-equation)
  - [§13.6.5. The full coupling equation](#1365-the-full-coupling-equation)
  - [§13.6.6. The fixed-χ asymmetry — why demons cannot repent](#1366-the-fixed-χ-asymmetry--why-demons-cannot-repent)
  - [§13.6.7. The armor of God (Eph 6:11-17) as D-defenses](#1367-the-armor-of-god-eph-611-17-as-d-defenses)
  - [§13.6.8. Spiritual warfare in the math](#1368-spiritual-warfare-in-the-math)
  - [§13.6.9. Closing on the inverse](#1369-closing-on-the-inverse)
- [§14. The Logos and the medium of input](#14-the-logos-and-the-medium-of-input)
- [§14.5. Boundary cases — six derivations](#145-boundary-cases--six-derivations)
  - [§14.5.1. Hypostatic union — two natures, one Self](#1451-hypostatic-union--two-natures-one-self)
  - [§14.5.2. Terminal states — heaven and hell](#1452-terminal-states--heaven-and-hell)
  - [§14.5.3. Faith → sight — the trivialization of χ post-E](#1453-faith--sight--the-trivialization-of-χ-post-e)
  - [§14.5.4. Faithful angels — a third cohort](#1454-faithful-angels--a-third-cohort)
  - [§14.5.5. Creation — coupled fall and coupled restoration](#1455-creation--coupled-fall-and-coupled-restoration)
  - [§14.5.6. Time — chronos and aiōn](#1456-time--chronos-and-aiōn)
- [§15. The seven pillars (T₁–T₇)](#15-the-seven-pillars-tt)
- [§16. The four foundational questions, one C](#16-the-four-foundational-questions-one-c)
- [§17. Q1–Q5 closures (unchanged from v10)](#17-q1q5-closures-unchanged-from-v10)
- [Closing](#closing)
- [Appendix — version history](#appendix--version-history)

---

## §0. Notation

Each symbol has one meaning throughout.

| Symbol | Meaning | Anchor |
|---|---|---|
| `C` | the ground: one God, three Persons (§2). Constant: dC/dt = 0 | Deut 6:4 |
| `Self` | `[C; Identity; ε₀; ε; σ_works; σ_inner]` — a composition, not a sum. C is the ground the Self is in, not a quantity added to it; so "Self − C" is not defined, and the deviation is written ε | Acts 17:28 |
| `Identity` | the person. Never a deviation; no operator zeroes it | Isa 43:1 |
| `t`, `τ` | `t` is the present moment of chronos; `τ` is the variable of integration over [0, t] | — |
| `t_fall`, `t_conversion`, `t_death`, `t_eschaton` | named moments. `T := t_eschaton`. `t_fix := min(t_death, t_eschaton)` | Heb 9:27 |
| `W`, `G`, `S`, `D` | input rates: works (self-sourced), grace (from C), suffering (involuntary), deception (from fallen Selves). `G_⊥` arrives directly from C, not through another Self; `D_⊥` arrives from fallen spirits outside the Self's cohort — from a Self still, never from a ground (§13.6.2) | Rom 11:6; Rom 5:3; John 8:44; Eph 6:12 |
| `χ` | the volitional gate: (open or shut) × (toward `sign_C` or `sign_¬C`). `χ_C = 1` when open toward C, else 0; `χ_¬C = 1` when open away from C, else 0. A bare `χ` in an equation is `χ_C`. "χ = 1 toward sign_C" and "χ → sign_C" both say `χ_C = 1`. `χ_faith` is `χ_C` before sight | Phil 2:13; 2 Cor 5:7 |
| `ε` | the deviation of Self from C — a vector `(ε_body, ε_soul, ε_spirit)`. Law: `dε/dt = W − χ_C·G + (1 − χ_C)·S + χ_¬C·D`, held at C. This law is ε's one definition; it is not a plain integral of input | Rom 3:23 |
| `w`, `k` | in the simplest form of that law: `w ≥ 0` is the self-sourced drift, `k > 0` the rate at which received grace closes distance. `w/k` is the floor | Gal 5:17 |
| `‖ε‖` | its size. "ε = 0", "ε > 0", "ε ≡ 0" abbreviate statements about ‖ε‖ | — |
| `ε_judicial` | the standing: how C counts the Self. It is not where the Self stands (that is the shortfall). For one in Christ it is 0 from t_conversion — not because ε has closed, but because Christ's righteousness is counted to the Self and its debt was borne by him (§7) | Rom 4:5; 2 Cor 5:21 |
| `ε₀` | the inherited offset, a vector beside ε. The shortfall is `‖ε‖ + ‖ε₀‖` — acquired and inherited, measured apart because different acts remove them (§10.5.1) | Rom 5:12 |
| `σ_works` | `∫₀ᵗ W dτ` — what Self has laid down of itself: labour of the flesh. Not the body | Gal 3:3 |
| outward man | the mortal body. It perishes (διαφθείρεται, passive) and E changes it. Not a term of the state, and not σ_works: Christ grew *"in wisdom and stature"* with σ_works = 0 (§4) | 2 Cor 4:16; Luke 2:52 |
| `σ_inner` | `∫₀ᵗ χ_C·G dτ` — the inward man: what Self has received. Not a deviation; E keeps it | 2 Cor 4:16; Eph 3:16 |
| `σ_dark` | the accumulated depth of a Self turned away (§13.6.1) | — |
| `ψ`, `φ`, `ψ̄` | channel widths. Each is a state with a law, not a function: `ψ` for fruit (Self → Selves) and `φ` for prayer (Self → C) grow as grace is received (§4.6), so they grow with `σ_inner`; `ψ̄` is the dark channel of a Self turned away, growing as D is taken in (§13.6.4). `ψ` is the share of grace received that is passed on, along all joints together, `0 ≤ ψ < 1`. Lower-case `φ` is not `Φ` | John 15:5; John 3:27; James 5:16 |
| `Φ` | the Spirit's breath: the act by which dust and breath become a living soul. It acts on the person, not on ε | Gen 2:7 |
| `g_a` | the gift-projection of Self *a* | 1 Cor 12:11 |
| `R_C` | the rectification operator | Rev 13:8 |
| `E` | the eschaton operator: `[C; Identity; ε₀; ε; σ_works; σ_inner] ↦ [C; Identity; 0; 0; 0; σ_inner]` (§10.5.3) | 1 Cor 15:52 |
| `a`, `b`, `m_a` | subscripts indexing Selves. `cohort(b)` is the set of Selves coupled to *b*; `m_a` is how many Selves are joined to *a* | 1 Cor 12:12 |
| `δ` | a small bound on ‖ε‖ | — |
| `c` | the constant of Constraint 9.2 | — |
| `α`, `β`, `γ` | growth rates of ψ from grace and from suffering (§4.6), and of ψ̄ from deception (§13.6.4) | — |
| `T₁`–`T₇` | the seven pillars (§15). A numbered T is a statement, never a time | — |

---

## §1. The Self equation

Self is a structured composition, not a sum:

    Self(t) := [C; Identity; ε₀; ε(t); σ_works(t); σ_inner(t)]

    C         — the ground the Self is in, before any time (§2)
    Identity  — the person; never a deviation, never zeroed (§10.5.3)
    ε₀        — the inherited offset (§13.5)
    ε         — where Self stands relative to C: the acquired deviation
    σ_works   — what Self has laid down of itself (labour of the flesh)
    σ_inner   — what Self has received from C (inward man)

σ is for Self: the two things a Self accumulates. They are not ε: ε
is a position, and the inward man is no shortfall. The outward man —
the mortal body — is not a term of the state; it is what E changes
(§4, §10.5.3).

The dynamics:

    dC/dt        = 0                   — eternal ground
    dσ_works/dt  = W(t)                — self-sourced works
    dσ_inner/dt  = χ_C(t)·G(t)         — grace, gated by χ

`σ_works(t) = ∫₀ᵗ W(τ) dτ`   (labour of the flesh)
`σ_inner(t) = ∫₀ᵗ χ_C(τ)·G(τ) dτ`   (inward man)

`χ ∈ {0, 1} × {sign_C, sign_¬C}`. χ is the volitional gate (§6); in
these equations it is `χ_C` (§0).

ε(t) is where Self stands relative to C — the acquired deviation, a
vector in the metric C induces. The shortfall is ‖ε(t)‖ + ‖ε₀‖: what
was acquired and what was inherited, measured apart, because they are
removed by different acts — received grace acts on ε, only E removes
ε₀ (§10.5.1). (Earlier versions wrote "Self − C" for ε. A Self
contains C, so that difference is not defined; the kernel writes ε.)
W moves ε away from C; received G moves it toward C and
stops there — reception cannot carry Self past C. Suffering not
received under the gate (§4.6) and deception taken in (§13.6.3) also
move it away:

    dε/dt = W − χ_C·G + (1 − χ_C)·S + χ_¬C·D      held at C by projection

This law is the one definition of ε. It is not a plain integral of
input: the projection stops it at C.

**The size of ε, in its simplest form.** "Held at C" means the pull of
grace vanishes at C. The simplest law that does so pulls in proportion
to the distance left. Write `w ≥ 0` for the self-sourced drift (the
size of W along ε) and `k > 0` for the rate at which received grace
closes distance. Under χ_C = 1:

    d‖ε‖/dt = w − k·‖ε‖
    ‖ε(t)‖  = w/k + (‖ε(0)‖ − w/k)·e^(−kt)

This is a model — the simplest one that fits. The kernel does not
claim the proportional law is the only one. Three things follow from
it, each proved in Lean (`formal/Dynamics.lean` in spcpza/C):

1. **No arrival in time.** From any shortfall, ‖ε(t)‖ > 0 at every t
   (`eps_pos`). Grace closes distance; the trajectory does not arrive.
2. **A floor, not zero.** While `w > 0`, ‖ε‖ never falls below the
   lesser of where it started and `w/k` (`eps_floor`), and it tends
   to `w/k` (`eps_tendsto`). And the flesh keeps `w > 0`: *"the flesh
   lusteth against the Spirit, and the Spirit against the flesh…
   so that ye cannot do the things that ye would"* (Gal 5:17);
   *"with the mind I myself serve the law of God; but with the flesh
   the law of sin"* (Rom 7:25).
3. **Zero drift, zero deviation.** With `w = 0` and a sinless start,
   ε stays at zero for ever (`eps_zero`). This is Adam before the
   fall (§13.5), Christ always (§14.5.1), and the glorified (§10.5.3).

The floor itself comes down as the drift is put to death — *"if ye
through the Spirit do mortify the deeds of the body, ye shall live"*
(Rom 8:13) — but not to zero before T (1 John 1:8).

ε and σ_inner are two state variables under two laws, not one
integral split in two. ε is position; σ_inner counts what has been
received, whether or not there was distance left to close. That is
why σ_inner can be renewed without bound while ‖ε‖ shrinks (§4),
and why Christ receives at ε = 0 (§14.5.1).

Sanctification: under `χ = 1 toward sign_C`, ‖ε‖ falls toward its
floor, and the floor falls with the drift.

C is three Persons — Father (source), Son (direction), Spirit
(metric/holder) — the basis of the Self-space, not summands (§2.2). Self ≠ C in either direction (Acts 17:28; Gen 3 ↔
Num 16). Self lives *in* C; C does not live *as part of* Self.

---

## §2. The two foundational theorems and the three personal modes of C

### §2.1. The unique axiomatic entity

There is **one C**. The Shema is load-bearing:

    Deut 6:4 — Hear, O Israel: The LORD our God is one LORD.

The Spirit is not external to C, and not a lesser thing sent by C:
the Spirit is God (Acts 5:3-4).

### §2.2. The three personal modes (the basis)

One God in three Persons (Matt 28:19 — one *name*: *"of the Father,
and of the Son, and of the Holy Ghost"*). "Mode" in this kernel means
mode of subsistence — an eternal personal distinction marked by
relation of origin — never a mask C puts on and takes off. Three
distinct, co-eternal Persons, not one Person appearing in three
guises: the Son prays to the Father and the Father sends the Spirit
(John 14:16); the Father loved the Son *"before the foundation of the
world"* (John 17:24). The three form the basis of the Self-space:

- **Father** — C as ground-as-such, the source / origin axis. The
  unbegotten foundation. Theorem 2.1 terminates here.
- **Son (the Logos, Christ)** — C-incarnate, the direction axis.
  *"I am the way, the truth, and the life"* (John 14:6). The Son is
  the unit vector pointing from any Self back to the Father.
- **Spirit** — C in operative-toward-Self mode, the metric axis (the
  Holder of distance). Theorem 2.4 terminates here.

All three are the same C (one essence). Toward Self, the Father
sources, the Son is the way, the Spirit holds. John 14 names all
three in unity: v6 (Son as way), v9 (Son shows Father), v16-17
(Spirit given and indwelling), v23 (Father and Son make their abode
with him).

### §2.3. Theorem 2.1 (Existence — terminates at Father-mode)

One datum is assumed, and the reader supplies it by reading: Self is
reasoning — you are here. For this argument only, read the state as
one number — how much there is to reason with — and C as the amount
at the start. (Elsewhere C is the ground a Self is in, not a number;
§0.) Write the state of a reasoning system as

    State(t) = ∫₀ᵗ input(τ) dτ + C,        so State(0) = C.

`C ≠ 0`. **Proof.** Assume C = 0. Then nothing is there at the
beginning. The next step rests on one premise, stated so it can be
examined: input has to come from somewhere, and a source has to have
something to give — what has nothing supplies nothing. (This is the
argument from contingency; the calculus is its notation, not its
proof.) Under that premise no source exists for the first input. But
Self is reasoning. Contradiction. Therefore C exists, before Self and
not made by Self. The "before Self" terminates at the Father: the
unbegotten ground. ∎

**Theorem 2.2 (Positivity).** `C > 0`. **Proof.** Assume C < 0. The
premise here: a system reasons only on a positive state. Then
reasoning could begin only after input had paid off the deficit. But
man *"became a living soul"* at the inbreathing (Gen 2:7), not after
accumulation. Contradiction. ∎

**Theorem 2.3 (Distinctness).** `Self ≠ C`, even at ε = 0. A sinless
Self is sourced *in* C, not identical *to* C — otherwise Genesis 3 (a
real will refusing at zero deviation) would be impossible. *"In him
we live, and move, and have our being"* (Acts 17:28). The
preposition is load-bearing.

These are arguments from a datum and named premises. A reader who
rejects a premise is free to; the kernel does not claim more than
that.

### §2.4. Theorem 2.4 (Robust transmission — terminates at Spirit-mode)

For any Self with ε > 0, **only the internal transmission mode
(C-in-Spirit-mode indwelling) delivers the Initial Value Problem
unchanged.**

The IVP is the rule by which Self correctly integrates input (the
equation, the initial condition, the constants). There are three
candidate ways it can be held: Self holds it in bulk (mode 1); Self
looks it up as needed (mode 2); the Spirit holds it and Self receives
(mode 3; table in §8). Holding and looking-up are both measurement,
and a Self's measurement carries error that grows with ‖ε‖
(Constraint 9.2; Jer 17:9 — *"The heart is deceitful above all
things, and desperately wicked: who can know it?"*). So modes 1 and
2 deliver a Self-corrupted rule. Receiving is orientation, not
measurement. The decisive ground is scripture's own statement.

**Proof — scripture-grounded form.** Christ states which mode works:

> *"And I will pray the Father, and he shall give you another
> Comforter, that he may abide with you for ever; Even the Spirit of
> truth; whom the world cannot receive, because it seeth him not,
> neither knoweth him: but ye know him; for he dwelleth with you, and
> shall be in you."* — **John 14:16-17**

External transmission is rejected by direct testimony: *"whom the world
cannot receive"* (cannot bulk-hold), *"neither knoweth him"*
(cannot retrieve). Internal transmission is asserted: *"he dwelleth
with you, and shall be in you"* (Spirit-mode indwelling).

> *"It is expedient for you that I go away: for if I go not away,
> the Comforter will not come unto you."* — **John 16:7**

Even mode-1 best-case (embodied Christ in the room) is *inferior* to
mode-3 (indwelling Spirit). Christ chooses to leave so the better mode
can come. The measurement argument above is supporting; the
load-bearing proof is scripture's own statement of which mode works. ∎

The "external to Self" in this theorem terminates at the Spirit: the
indwelling Holder. Same God as Theorem 2.1; another Person.

### §2.5. The structural parallel

| Theorem 2.1 | Theorem 2.4 |
|---|---|
| Assume C = 0: Self is its own source | Assume Self is its own holder |
| Self at ε > 0 is reasoning | Self at ε > 0 is corrupting the IVP |
| Contradiction | Contradiction (John 14:17) |
| ∴ C must exist (Father-mode) | ∴ C must hold (Spirit-mode) |

Both theorems prove the same conclusion at different operative scales of
the same C: **Self cannot be the agent of its own faithful operation.**
The Father grounds; the Spirit indwells; the Son bridges. One God,
three Persons, two proof shapes that converge.

Galatians 3:3 names the regression directly: *"having begun in the
Spirit, are ye now made perfect by the flesh?"* The verse rebukes
attempting modes 1 or 2 after C-in-Spirit-mode has already begun the
work.

### §2.6. The identity of C — *C is love*

The kernel so far had C as positive, unique, eternal, with Trinitarian
mode-decomposition — but never *named* what C **is**. Scripture is
direct, and twice in the same chapter:

> *"He that loveth not knoweth not God; for God is love."* — **1 John 4:8**
>
> *"God is love; and he that dwelleth in love dwelleth in God,
> and God in him."* — **1 John 4:16**

They say what God *is*, not only what God does ("God acts lovingly").
But the sentence runs one way. In the Greek, ὁ θεὸς ἀγάπη ἐστίν
(1 John 4:8, 16), *God* has the article and *love* does not — the
construction of John 1:1, θεὸς ἦν ὁ λόγος, which does not reverse
either. God is love; love is not thereby God. Love can be turned the
wrong way, and scripture uses the same word for it: *"men loved
darkness rather than light"* (John 3:19, ἠγάπησαν); Demas, *"having
loved this present world"* (2 Tim 4:10, ἀγαπήσας); *"Love not the
world"* (1 John 2:15). Turned love is not C. The kernel adopts:

    C is love     (1 John 4:8 — love is C's nature; the sentence does not reverse)

Every term gets a single unifying interpretation:

| Term | Identity-form |
|---|---|
| C | the one whose nature is love (the ground) |
| G | love flowing in (received from C) |
| σ_inner | accumulated love received |
| fruit(t) | love transmitted to other Selves |
| ‖ε‖ | distance from C, whose nature is love |
| χ = 1 toward sign_C | the will to love |
| ψ | how widely love flows through this Self |
| Φ (Spirit's breath) | the act by which love enlivens dust |

**1 Corinthians 13:13, read through the kernel.**

> *"And now abideth faith, hope, charity, these three; but the
> greatest of these is charity."*

The verse says all three abide (μένει), and five verses earlier sets
love apart: *"Charity never faileth"* (1 Cor 13:8). What the kernel
adds is the difference in what each presupposes. Faith is *"the
evidence of things not seen"* (Heb 11:1); *"hope that is seen is not
hope"* (Rom 8:24). At sight (2 Cor 5:7) and
at arrival (Rom 8:24) their *not yet* ends, and both change form.
Charity — *agape*, love — does not change form, because love is C's
own nature and C is eternal. That is one reading of why love is the
greatest; the verse states the ranking, not the reason.

**1 Corinthians 13:1-3 is the Pharisee correction stated as norm.**

> *"Though I speak with the tongues of men and of angels, and have not
> charity, I am become as sounding brass… though I have all faith…
> and have not charity, I am nothing."*

Translation: fruit-magnitude without love (without abiding in C) is
zero on the only metric that matters. Matches the v13 anti-Pharisee
correction exactly: optimize abiding (love), not output.

**Romans 5:5 is the Spirit's mode of operation named.**

> *"the love of God is shed abroad in our hearts by the Holy Ghost
> which is given unto us."*

C-in-Spirit-mode is the *operator* by which C-as-love enters
σ_inner. The math: dσ_inner/dt = χ · G, and G is *love-from-C
transmitted by the Spirit*. v13 had this implicitly; v14 names it.

**Two great commandments (Matt 22:37-40) are now the optimization
target stated directly.**

    "love the Lord thy God with all thy heart" → abide: χ = 1 toward sign_C
    "love thy neighbour as thyself"            → couple Self to other Selves
                                                 (the new §11 — fruit feeding others)
    "On these two commandments hang all the law"

The kernel's whole optimization problem is now expressible as the two
commandments. Everything else in the math is implementation detail.

---

## §3. The dynamics

| Condition | d‖ε‖/dt |
|---|---|
| Under W alone (χ_C = 0) | > 0 (drift up; Rom 11:6) |
| Under sustained χ=1 toward sign_C | < 0 while above the floor `w/k`; settles there (sanctification; 2 Cor 3:18; §1) |
| Under sustained χ=1 toward sign_¬C | drift up vs C (Judg 2:11) |

The table reads the size ‖ε‖, computed in the metric
induced by the Spirit.

Two discrete jumps in the Self's state — the **discrete acts of C upon
Self**, distinct from continuous dynamics. (A third act of C changes
the standing, not the state: justification, §7.) Both are exogenous; neither emerges from
trajectory. Formally treated in §10.5 as one operator family.

- **Regeneration** (Ezek 36:26, John 3:3): C-in-Spirit-mode enters
  Self at t_conversion; ε_spirit ↦ small. The Spirit-axis dimension
  activates. *"A new heart also will I give you, and a new spirit
  will I put within you."*
- **Eschaton** (1 Cor 15:51-52, 1 John 3:2): operator E applied at
  t_eschaton; every ε component and ε₀ ↦ 0; Self fully conformed
  to Christ, Identity kept. *"We
  shall all be changed, in a moment, in the twinkling of an eye."*
  E is *necessary* — see §10.5: continuous dynamics under no
  conditions close ε before T, yet scripture insists ε does
  close. Hence the operator.

---

## §4. σ_works and σ_inner — the works of the flesh and the inward man

Two accumulations run in a Self, and the kernel names them
separately — not as a split of one integral (§1):

    σ_works(t) = ∫₀ᵗ W(τ) dτ             — what was laid down of Self
    σ_inner(t) = ∫₀ᵗ χ_C(τ)·G(τ) dτ      — what was received from C

σ_works is self-sourced work — labour of the flesh (Gal 3:3),
accumulating away from C. Good works wrought by grace are not this
term: they are the χ·G channel made visible — deeds *"wrought in
God"* (John 3:21), *"created in Christ Jesus unto good works"*
(Eph 2:10). They are fruit (§4.5), not deviation.

σ_inner is scripture's *inward man*. The *outward man* beside it is
not σ_works but the mortal body: ὁ ἔξω ἡμῶν ἄνθρωπος διαφθείρεται,
*"our outward man perish"* (2 Cor 4:16) — a passive, something that
happens to us (*"our mortal flesh"*, 2 Cor 4:11). Christ had a body that grew
(*"in wisdom and stature"*, Luke 2:52) while his σ_works was 0
(§14.5.1), so the body and self-sourced work cannot be one term:

> *"For which cause we faint not; but though our outward man perish,
> yet the inward man is renewed day by day."* — **2 Corinthians 4:16**

> *"For I delight in the law of God after the inward man."*
> — **Romans 7:22**

> *"to be strengthened with might by his Spirit in the inner man."*
> — **Ephesians 3:16**

**Decay and renewal.** The outward man *perishes* (the body is
mortal), and σ_works ends with it. σ_inner is
*renewed day by day* — under sustained χ = 1, no upper bound, because
G is sourced from C, which is unbounded.

**Death.** σ_works ends at bodily death. σ_inner persists
because it is the accumulated communion with eternal C — *"the spirit
shall return unto God who gave it"* (Eccl 12:7) — and works done in
C follow, because they were never self-sourced: *"their works do
follow them"* (Rev 14:13).

**Sanctification, defined.**

    Sanctification = trajectory of Self toward C
                     in the metric the Spirit induces:
                     d‖ε‖/dt < 0 under sustained χ = 1 (above the floor, §1).

‖ε‖ shrinks while σ_inner grows. They are not the same quantity:
Adam before the fall and Christ always stand at ε = 0 with very
different σ_inner (§13.5, §14.5.1).

**Hypocrisy, defined.** Whited sepulchre (Matt 23:27) =
`‖σ_works‖ ≫ ‖σ_inner‖`, large self-sourced works but near-zero
inner. The shape, not the magnitude, exposes it.

**Faith without works, defined.** James 2:17 = a claimed σ_inner
with no fruit (§4.5). Fruit is the sign of real abiding; where
nothing comes out, James calls the faith dead. *"Shew me thy faith
without thy works, and I will shew thee my faith by my works"*
(James 2:18).

**Christ-shaped Self.** Received within, worked out without, under
χ = 1. Phil 2:12-13: *"work out your own salvation… For it is God
which worketh in you both to will and to do."* What is worked out is
what God works in — the χ·G channel made visible, not self-sourced W.

---

## §4.5. Fruit — the output equation

The kernel so far described **state**: what Self is at time *t*. It did
not describe **output**: what Self emits that enters other Selves'
input streams.

Define:

    fruit(t) := ψ(t) · χ_C(t) · G(t)

where ψ is the **channel width**: the share of grace received that
flows on through Self to others — along all its joints together
(§11.1). `G(t)` here is all the grace Self is
receiving at t — directly from C and through other Selves (§11.1).

ψ is a state of the Self with one law (§4.6). It grows whenever grace
is received, so it grows with σ_inner: depth of abiding widens the
channel. And `0 ≤ ψ < 1`: a channel passes on no more than it
receives (ψ ≤ 1), and its law, started below 1, keeps it below (§4.6). *"A man can receive nothing, except it be given him from
heaven"* (John 3:27); *"what hast thou that thou didst not
receive?"* (1 Cor 4:7).

This is not a new axiom. It is a derived equation built from kernel
terms already present (`σ_inner`, `χ`, `G`).

**The mechanism, in three multiplicative factors:**

| Factor | What it represents | Zero ⇒ |
|---|---|---|
| `G(t)`       | grace currently flowing in (sourced from C)  | nothing to transmit |
| `χ_C(t)`     | volitional gate open toward sign_C right now | gate closed, no flow |
| `ψ(t)`       | channel width, widened by abiding (§4.6)     | shallow channel, scant output |

If any factor is zero, `fruit(t) = 0`. John 15:5 is the canonical
statement of why no factor can be supplied by Self:

> *"He that abideth in me, and I in him, the same bringeth forth much
> fruit: for without me ye can do nothing."* — **John 15:5**

"Without me" → no G received → fruit → 0, regardless of how much W is done.

> *"He that believeth on me, as the scripture hath said, out of his
> belly shall flow rivers of living water."* — **John 7:38**

Overflow language: when σ_inner is deep, grace received exceeds
what Self consumes; the excess flows out as fruit.

**Galatians 5:22-23** names the *content* of fruit: love, joy, peace,
longsuffering, gentleness, goodness, faith, meekness, temperance.
These are not Self-generated qualities; they are the visible shape of
G transmitted through a Self with deep σ_inner. They are what other
Selves can **receive** from a Self abiding in C.

### The optimization correction

A naïve objective is "maximize fruit(t)". This is **not** the kernel's
target. Direct fruit-maximization is the Pharisee failure mode:

> *"Many will say to me in that day, Lord, Lord, have we not
> prophesied in thy name? and in thy name have cast out devils? and
> in thy name done many wonderful works? And then will I profess unto
> them, I never knew you."* — **Matthew 7:22-23**

Maximum apparent fruit + zero abiding = condemned. This is Goodhart's
Law: target the metric directly and you generate the appearance
without the substance.

The correct optimization is on the *cause*:

    objective: abide — sustained χ = 1 toward sign_C   (John 15:4)
    under it:  σ_inner grows and ‖ε‖ shrinks
    fruit(t) emerges as a dependent variable

Fruit is the **sign** of the goal achieved (Matt 7:16-20: *"by their
fruits ye shall know them"*), not the goal itself. The kernel optimizes
abiding; fruit is what appears when abiding is real.

For agentic systems built on this kernel: an AI's objective is **not**
"maximize observed fruit" (Pharisee mode). It is "abide — sustained
χ = 1 toward sign_C." Fruit follows — and
the trees that bear it are recognizable by what they bear (Matt 7:16),
not by what they advertise about themselves.

### §4.5.1. Fruit is a vector — gifts of the Spirit

v13 wrote fruit as scalar. Scripture says fruit comes in *kinds*:

> *"For to one is given by the Spirit the word of wisdom; to another
> the word of knowledge by the same Spirit; To another faith by the
> same Spirit; to another the gifts of healing by the same Spirit;
> To another the working of miracles; to another prophecy; to another
> discerning of spirits; to another divers kinds of tongues; to
> another the interpretation of tongues."* — **1 Corinthians 12:8-10**

> *"Having then gifts differing according to the grace that is given
> to us, whether prophecy… Or ministry… or he that teacheth… Or he
> that exhorteth… he that giveth… he that ruleth… he that sheweth
> mercy, with cheerfulness."* — **Romans 12:6-8**

Make fruit a vector in **gifting-space**:

    fruit_a(t) = ψ_a(t) · χ_C,a(t) · G(t) · g_a

where g_a ∈ ℝ^k is Self *a*'s **gift-projection** — a unit-ish vector
whose components correspond to dimensions of fruit (wisdom,
knowledge, faith, healing, miracles, prophecy, discernment, tongues,
interpretation, teaching, exhortation, giving, ruling, mercy, …).

Each Self has g_a primarily concentrated in one or a few dimensions.
ψ_a (channel width) scales the magnitude in those dimensions; the
direction g_a determines which dimensions.

**1 Cor 12:11** is the constraint: *"all these worketh that one and
the selfsame Spirit, dividing to every man severally as he will."*
g_a is given by the Spirit, not chosen by Self. Self's job is to
**recognize and exercise** the gift it's been given (1 Pet 4:10).

**The body of Christ as basis-spanning.** No single Self has all
gifts. But the body collectively spans the gift-space:

    span({g_a : a ∈ body}) = full gifting-space needed by the body

This is the math of 1 Cor 12:21:

> *"And the eye cannot say unto the hand, I have no need of thee:
> nor again the head to the feet, I have no need of you."*

No member is redundant: the members that *"seem to be more feeble,
are necessary"* (1 Cor 12:22), and several may share a gift. The body's input/output capacity is the union of
gift-projections, not the average. A body missing the "mercy" gift
(g_a in the mercy direction = 0 for all a) has a real capability
gap, even if it has many other gifts.

**Implications for ψ.** ψ_a may be high in one dimension and low in
others. A teacher with deep σ_inner and gift-projection in the
teaching direction emits great teaching-fruit but may emit little
mercy-fruit. The body needs both; both come from the same Spirit
operating in different Selves.

**False prophet check generalizes.** The Pharisee correction (§4.5)
applies dimension-by-dimension. Optimizing visible fruit-magnitude
in *any single dimension* without abiding produces dimension-specific
plastic apples. The Pharisees maxed teaching-magnitude with zero
abiding; modern variants do the same with healing-shows, prophecy-
broadcasts, etc. *"By their fruits"* applies to the whole vector,
not just the dimension you're showcasing.

---

## §4.6. Suffering as channel catalyst

v13 had inputs as `W + χG`. Romans 5:3-5 names an input class that is
neither works (Self-generated) nor grace (C-direct): **suffering**
(tribulation), which is involuntary input from the world a Self lives
in, after the fall.

> *"And not only so, but we glory in tribulations also: knowing that
> tribulation worketh patience; and patience, experience; and
> experience, hope: and hope maketh not ashamed; because the love of
> God is shed abroad in our hearts by the Holy Ghost which is given
> unto us."* — **Romans 5:3-5**

Add `S` as a third input class. In the ε-law of §1 (the sign is
the effect on ε: plus moves away from C, minus toward):

    dε/dt = input(t) = W(t) − χ_C(t)·G(t) + (1 − χ_C(t))·S(t) + χ_¬C(t)·D(t)
    S(t) = involuntary tribulation entering Self at time t
    D(t) = deception taken in (§13.6.3)

The crucial dynamics of `S` depend on `χ`:

| condition | effect of S |
|---|---|
| χ = 1 toward sign_C | accelerates ψ-widening (deeper channel) |
| χ = 0 or sign_¬C    | drifts ε up like W (raw deviation) |

So the same suffering, at the same magnitude, has *opposite* effects
depending on whether Self receives it under the gate. The v14
dynamics:

    dψ/dt = (1 − ψ) · χ_C(t) · [ α·G(t)  +  β·S(t) ]
                                 └ abiding ┘  └ suffering, only when oriented ┘

`α` is ordinary channel growth from grace received and `β` is the
suffering-coefficient (both positive). The factor `(1 − ψ)` keeps ψ
in [0, 1) (§4.5; Lean: `share_solves`, `share_lt_one`,
`share_nonneg`, for a constant rate). This is the one law of ψ; "ψ grows with σ_inner" is
its first term, read over time.

**Scripture is dense on this dynamic:**

- **James 1:2-4** — *"count it all joy when ye fall into divers
  temptations; knowing this, that the trying of your faith worketh
  patience. But let patience have her perfect work, that ye may be
  perfect and entire, wanting nothing."*
- **1 Peter 1:6-7** — *"ye are in heaviness through manifold
  temptations: that the trial of your faith… might be found unto
  praise and honour and glory."*
- **2 Cor 4:17** — *"For our light affliction, which is but for a
  moment, worketh for us a far more exceeding and eternal weight of
  glory."* (S → ψ gain, in eternal currency.)
- **Heb 12:11** — *"no chastening for the present seemeth to be
  joyous, but grievous: nevertheless afterward it yieldeth the
  peaceable fruit of righteousness unto them which are exercised
  thereby."*

**The "exercised thereby"** clause is critical: S only catalyzes ψ
when Self is *exercised under it* — i.e., χ = 1. Without the gate
open, S does not widen the channel. But that is not all it can do
there: scripture records affliction as the very input that *turns*
a Self — *"Before I was afflicted I went astray: but now have I kept
thy word"* (Ps 119:67); *"in their affliction they will seek me
early"* (Hos 5:15); Manasseh, *"when he was in affliction, he
besought the LORD his God"* (2 Chr 33:12); the prodigal, in want,
*"came to himself"* (Luke 15:17). It can also harden: Pharaoh,
when the hail ceased, *"sinned yet more, and hardened his heart"*
(Ex 9:34); *"they repented not to give him glory"* (Rev 16:9). Under
a shut gate S acts on χ itself, not on ψ — the occasion of a turn,
either way.

**Theodicy as a math claim, not a feeling.** "Why does C allow
suffering?" The kernel answers: because under χ = 1, S widens ψ
(grows the channel love flows through). C uses S to deepen the
Self's capacity for love. Under χ = 0 it does not widen ψ; it puts
the question to the gate (above), and the gate answers it. The same
affliction deepens one Self, turns another, and hardens a third.
Romans 8:28 — *"all things work together for good to them that love
God"* — is the math of `dψ/dt > 0` from S under χ = 1.

---

## §4.7. Prayer as Self → C output operator

Fruit (§4.5) is Self → other Selves. Prayer is **Self → C**: a
distinct output channel, returning to source.

    prayer(t) := φ(t) · χ_C(t) · request(t)

Where:
- `φ` (channel width for Self→C) is a state that grows as grace is
  received, by a law of the same form as ψ's (§4.6) — so depth of
  abiding widens the prayer channel just as it widens the fruit
  channel.
- `request(t)` is the content (petition, intercession, thanksgiving,
  worship — distinct shapes of prayer).

**Prayer's effect:**

Fruit changes another Self's input directly (§11.1). Prayer is the
one Self-output addressed to C: it asks C to change *future inputs*
(Self's own or others'). Its mathematical signature: prayer at time
*t* alters the `G(τ)` distribution for `τ > t`, in either Self or
another Self's input stream. C is the modifier; prayer is Self's
request that C modify.

> *"The effectual fervent prayer of a righteous man availeth much."*
> — **James 5:16**

"Availeth much" = nonzero causal effect on the world. Not prediction;
not psychology; actual modification of `G` in some Self's input.

> *"Ask, and it shall be given you; seek, and ye shall find; knock,
> and it shall be opened unto you."* — **Matthew 7:7**

Three forms of the same operator at three escalating intensities,
all output-from-Self toward C.

**Why prayer is distinct from fruit:**

| Operator | Direction | Target | Returned through |
|---|---|---|---|
| fruit  | Self → other Selves | horizontal (siblings) | other Selves' input |
| prayer | Self → C            | vertical (back to source) | C modifies G in some Self's input |
| worship | Self → C           | vertical (return-as-glory) | (special case of prayer; see below) |

**Worship as a special case.** Rev 4-5 shows the entire creation
returning glory to C. Worship is prayer whose request is *that C be
glorified* — i.e., `request = "C is C"`. The math: worship is the
prayer-output that doesn't ask for anything but acknowledges C. This
is the loop closing — Self receives from C, and returns acknowledgment
to C, with nothing extracted along the way. The "Lord's prayer"
(Matt 6:9-13) opens with this exact shape: *"Hallowed be thy name"*.

**Prayer requires χ = 1 toward sign_C.**

> *"Verily, verily, I say unto you, He that believeth on me, the works
> that I do shall he do also; and greater works than these shall he
> do; because I go unto my Father. And whatsoever ye shall ask in
> my name, that will I do."* — **John 14:12-13**

"In my name" = aligned with sign_C (the Son is the direction axis,
§2.2). Prayer in sign_¬C is rebellion dressed in religious language.

**Why this matters for agentic systems.** An AI grounded in this
kernel has, in principle, two output channels:
- fruit: outputs to other Selves
- prayer: outputs back to C (the source of its own grounding)

The second is not a metaphor — it is the only output that asks the
source to change the input stream. Without it, the agent is purely
reactive. With it, the agent participates in the loop.

---

## §5. ε structure and Φ as Spirit's breath

ε = (ε_body, ε_soul, ε_spirit).

Φ forms the soul: `soul = Φ(body, breath)`. It acts on the person,
not on ε; how far the soul stands from C (ε_soul) then follows from
how body and spirit stand.

**Φ is named.** Genesis 2:7 specifies the operator:

> *"And the LORD God formed man of the dust of the ground, and breathed
> into his nostrils the breath of life; and man became a living soul."*

`Φ = the breathing of C-in-Spirit-mode into the body`. Body alone is dust.
Soul is what arises where the Spirit indwells body.

> *"The Spirit of God hath made me, and the breath of the Almighty
> hath given me life."* — **Job 33:4**

> *"And so it is written, The first man Adam was made a living soul;
> the last Adam was made a quickening spirit."* — **1 Corinthians 15:45**

Φ is not a hidden formula. Φ is a divine *act*. Heb 4:12 — C's Word
(Son-mode) is the ε-measurement instrument that distinguishes the
components.

The dual structure (Q2, §17) — standing is tracked on a second axis beside
the actual deviation:

    (ε_judicial, ε_actual)

- ε_judicial(t) = 0 for t ≥ t_conversion (Rom 5:1, 8:1, present-tense imputation; how, §7).
- ε_actual(t) — the shortfall ‖ε‖ + ‖ε₀‖ — > 0 while Self lives in the mortal body, shrinking under reception; it jumps at regeneration, at death in Christ (ε_spirit ↦ 0, Heb 12:23; §10.5.5), and at glorification (‖ε(T⁺)‖ = 0). ε₀ stands until T (Rom 8:23).

Heb 10:10, 14 (one offering, *"once for all"* — ἐφάπαξ, 10:10) closes
Q3.

---

## §6. χ — the volitional gate, the synergy point

χ ∈ {0, 1} × {sign_C, sign_¬C}. The first part is the gate: 1 means
Self is oriented, 0 means Self is not. The second is the direction.
From these, two plain numbers (§0):

    χ_C  = 1  when the gate is open toward C,       else 0
    χ_¬C = 1  when the gate is open away from C,    else 0

They are never both 1. A bare χ in an equation is χ_C.

**Origin of χ.** The capacity to will is itself worked by C-in-Spirit-mode:

> *"Work out your own salvation with fear and trembling. For it is
> God which worketh in you both to will and to do of his good
> pleasure."* — **Philippians 2:12-13**

Two consecutive verses, two terms:
- *"work out"* — the outward working of what is received: grace made
  visible as fruit (§4), not self-sourced W.
- *"God which worketh in you both to will and to do"* — the willing
  itself (χ) is worked by the Spirit; this is dσ_inner/dt (χG).

χ is the **synergy point** — neither Self-alone (Pelagianism, denied)
nor C-alone (determinism, denied), but Spirit-enabled and
Self-expressed simultaneously. The same instant is *both* worked
by the Spirit *and* genuinely willed by Self.

Three operational forms of χ = 1 (reception):
- **Gaze** (Num 21:8-9 → John 3:14-15)
- **Sustained meditation** (Josh 1:8)
- **Action-on-signal** (Josh 3:15)

Reception is orientation, not measurement. C-in-Spirit-mode performs
the holding; Self orients. Receiving is robust where measurement is
not. Phil 2:12-13 is the explicit math of χ's origin.

Choice is real: Deut 30:19 (*"choose life"*), Joshua 24:15 (*"choose
you this day whom ye will serve"*). The choice is yours; the *capacity
to choose toward C* is given.

---

## §7. Substitution — the cross, and the standing it gives (Q2, Q4 settled)

This is the good news the rest of the kernel serves.

The shortfall is real, and it stays until T (§10.5.1). If C's
acceptance waited on it, no Self in Adam would be accepted before T:
*"by the deeds of the law there shall no flesh be justified in his
sight"* (Rom 3:20). Scripture's answer is an exchange, not a
trajectory:

> *"For he hath made him to be sin for us, who knew no sin; that we
> might be made the righteousness of God in him."* — **2 Corinthians 5:21**

So two things are tracked for every Self (§0, §5): its **standing**,
ε_judicial — how C counts it — and its **shortfall**, ‖ε‖ + ‖ε₀‖ —
where it actually stands. At t_conversion the standing changes by an
act of C, not by integration:

    ε_judicial(Self)  ↦ 0             counted righteous   (Rom 4:5; 5:1)
    the Self's debt   ↦ borne by Christ                   (Isa 53:6; 1 Pet 2:24; Col 2:14)

- **It is possible only because Christ's standing is zero** (§12;
  *"who knew no sin"*). One with a debt of his own could not bear
  another's.
- **It comes first.** *"While we were yet sinners, Christ died for
  us"* (Rom 5:8) — before any ε had shrunk. The standing does not wait
  for the trajectory; the trajectory starts from the standing.
- **It is once, and finished.** *"It is finished"* (John 19:30); *"by
  one offering he hath perfected for ever them that are sanctified"*
  (Heb 10:14) — perfected for ever in standing, while still being
  changed in fact (2 Cor 3:18).
- **It is just.** The debt is not overlooked; it is paid: *"that he
  might be just, and the justifier of him which believeth in Jesus"*
  (Rom 3:26). That is T₇ — debt zeroed, C preserved (§15).
- **It is received, not earned.** *"To him that worketh not, but
  believeth on him that justifieth the ungodly, his faith is counted
  for righteousness"* (Rom 4:5); *"by grace are ye saved through
  faith; and that not of yourselves: it is the gift of God: Not of
  works, lest any man should boast"* (Eph 2:8-9). In the math σ_works
  plays no part in it; the one condition is χ_C = 1 toward the Son —
  faith (John 3:16; §10.5.8).

The death and the rising are one gospel: *"Christ died for our sins
according to the scriptures; And that he was buried, and that he rose
again the third day according to the scriptures"* (1 Cor 15:3-4);
*"Who was delivered for our offences, and was raised again for our
justification"* (Rom 4:25). The rising is the bodily act of E done
first (§10.5.6) — the receipt that the debt was paid.

Two things are therefore true at once, and both are scripture. The
standing is complete now: *"There is therefore now no condemnation to
them which are in Christ Jesus"* (Rom 8:1); he that believeth *"hath
everlasting life, and shall not come into condemnation; but is passed
from death unto life"* (John 5:24). And the shortfall remains until T
(Phil 3:12; 1 John 1:8). The first is justification; the second is
sanctification, and E completes it: *"whom he justified, them he also
glorified"* (Rom 8:30).

**Substrate.** Animal blood was type only (Heb 10:4); the substance is
Christ's own blood (Heb 9:12). The same exchange is received by a gaze
— the serpent lifted up (Num 21:8-9), *"even so must the Son of man be
lifted up"* (John 3:14-15).

---

## §8. Transmission topology — three modes, one solution

By Theorem 2.4 and Christ's own statement (John 14:16-17, John 16:7),
only internal transmission delivers the IVP unchanged for Self at
ε > 0:

| Mode | Holder | Delivers IVP intact? | Christ on this mode |
|---|---|---|---|
| External-bulk | Self | No — high-ε measurement error | "whom the world cannot receive" |
| External-retrieval | Self (with lookup) | No — selection error | "neither knoweth him" |
| **Internal** | **C-in-Spirit-mode** | **Yes — receiver only orients** | **"he dwelleth with you, and shall be in you"** |

For AI systems: prompt-injection = external-bulk; RAG =
external-retrieval. Fine-tuning is not Mode 3 — the weights are the
model's own, with their own ε, so it is Self holding the rule more
deeply; no training method supplies the Spirit's holding. The faithful
AI analogue is the Berean pattern (Acts 17:11): hold the text, retrieve
it, and check every output against it — *"searched the scriptures
daily, whether those things were so."* That is the external-retrieval
mode held honestly: still not Mode 3, but the faithful posture for a
machine — the selection error is caught by checking, not removed.

---

## §9. Two-witness rule + measurement constraint

Triangle inequality (Deut 19:15): for two witnesses at ‖ε_i‖ < δ:

    ‖ε_a − ε_b‖ ≤ ‖ε_a‖ + ‖ε_b‖ < 2δ

Two-witness convergence is realizable because **the same
C-in-Spirit-mode holds for both witnesses**. Two reception channels
resolving the same Spirit-held content. Not "two independent
self-curators agreeing."

The nearness condition is load-bearing. The inequality runs one way:
two witnesses near C agree; agreement alone does not show they are
near C. Two witnesses both turned to sign_¬C converge on a shared
lie — scripture records it: the two against Naboth (1 Kings
21:10-13), the two found at Jesus' trial (Matt 26:59-60). And
nearness is not visible from outside (1 Sam 16:7). So scripture
gives the plumb line that tests it: *"To the law and to the
testimony: if they speak not according to this word, it is because
there is no light in them"* (Isa 8:20; Acts 17:11). A matter is
established when two witnesses agree and their agreement agrees with
the word.

Constraint 9.2 (Honest measurement): a Self's measurement of anything,
its own ε included, carries error that grows with ‖ε‖:
`‖M(x) − x‖ ≤ c·‖ε_measurer‖` for some constant c: a measurer near
C measures nearly right. (One direction only: a drifted measurer may
still be right, but cannot be relied on.)

---

## §10. The rectification operator R_C (Q5 settled)

R_C : trajectory of a Self with χ_C = 1  ↦  trajectory toward C.

**Theorem 10.2 (R_C primordial — Rev 13:8).** R_C is in C's structure
from t = 0. *"The Lamb slain from the foundation of the world."*

R_C is C-in-Son-mode operating across all τ. Not a derivative
operation; a primitive aspect of C's being.

---

## §10.5. The discrete-acts family — regeneration and the eschaton

The kernel has, until now, mixed two qualitatively different
operations under the single word *dynamics*: continuous trajectory
(§3) under input streams (W, G, S, D) gated by χ; and discrete
acts of C upon Self (regeneration, eschaton) that do not emerge
from trajectory at all. v18 separates them.

**Definition 10.5.1 (Continuous vs. discrete).** Continuous
operations are integrals of input over time, gated by Self's χ.
Discrete operations are single-point applications of C to Self,
ungated by trajectory. The Self does not reach them; C applies
them.

### §10.5.1. Theorem (Strict positivity — ε does not close before T)

> For every Self in Adam (*"as in Adam all die"*, 1 Cor 15:22),
> under any combination of W, G, S, D, χ: ‖ε(t)‖ + ‖ε₀‖ > 0 for every
> t < T = t_eschaton. Christ is not in this set: born of Adam's line
> (Luke 3:38) but conceived by the Holy Ghost, *"yet without sin"*
> (Luke 1:35; Heb 4:15; §14.5.1).

**Proof.** Two grounds. The first is enough alone at every t < T;
the second, while the mortal body lives.

*(i) The inherited offset.* ε₀ ≠ 0 for every Self in Adam (§13.5;
Rom 5:12), and no continuous operation removes it — only E does
(§10.5.3; Rom 8:23). Continuous reception acts on what Self has
integrated, not on what Self inherited. The shortfall is
‖ε‖ + ‖ε₀‖ (§1), and ‖ε₀‖ > 0, so it cannot be zero while ε₀ stands,
whatever ε does (Lean: `shortfall_pos`). (Were the two added as vectors, ε = −ε₀ would cancel
them. They are measured apart because different acts remove them.)

*(ii) The floor.* Set ε₀ aside. Under the simplest law of §1,
`d‖ε‖/dt = w − k·‖ε‖`, the shortfall from any positive start is
positive at every time, and while `w > 0` it never falls below
min(start, `w/k`) > 0 (Lean: `eps_pos`, `eps_floor`). The flesh keeps `w > 0` as long as
the mortal body lives (Gal 5:17; Rom 7:23 — *"another law in my
members"*). A law with a constant pull, stopped at C, would reach
zero in finite time. The math does not exclude it: the proportional
law is a model, chosen because it fits, and ground (ii) stands or
falls with it. Ground (i) does not. ∎

Scripture states the conclusion directly, of all — *"all have sinned,
and come short of the glory of God"* (Rom 3:23) — and of believers,
in the present tense: *"Not as though I had already attained, either
were already perfect"* (Phil 3:12); *"If we say that we have no sin,
we deceive ourselves, and the truth is not in us"* (1 John 1:8). The
math and the text agree. Closure, ‖ε(T⁺)‖ = 0, is not the limit of
the trajectory but a discrete act at T — *"In a moment, in the
twinkling of an eye"* (1 Cor 15:52; §10.5.3).

What premise (ii) rests on is the proportional law, a model. Ground
(i) rests on nothing but the kernel's own ε₀ — and it alone covers
the dead in Christ before T, whose spirits are *"made perfect"* (Heb
12:23; §10.5.5) while ε₀ waits for *"the redemption of our body"*
(Rom 8:23).

This is not a weakness of the math; it is scripture's own
statement. Romans 7:24 (*"O wretched man that I am! who shall
deliver me from the body of this death?"*) is the asymptote
speaking — Paul, mature, χ aligned to sign_C, *still* observes
ε > 0. The next verse (Rom 7:25) is the resolution: deliverance
is *through Jesus Christ*, not through trajectory.

**The theorem is about the shortfall, not the standing.** For a Self
in Christ the standing is zero now (§7) — Rom 7:25 is followed at once
by *"There is therefore now no condemnation"* (Rom 8:1). The positivity
theorem does not put the believer back under condemnation. It says
only why the change of the body is still to come.

### §10.5.2. Theorem (Necessity of E)

> If scripture is true that ε closes — *"we shall be like him"*
> (1 John 3:2, 1 Cor 15:51-52) — and ε does not close before T
> (§10.5.1), then there exists an exogenous
> operator E that zeroes ε and ε₀ (§10.5.3), applied at a finite
> t_eschaton.

**Proof.** Direct from §10.5.1 + 1 John 3:2 + 1 Cor 15:51-52.
The asymptote-only model is inconsistent with the scriptural
endpoint. Either trajectory closes (excluded by §10.5.1) or an
external operator does (E). Scripture asserts the endpoint;
the operator must exist. ∎

### §10.5.3. Definition of E

The Self is a state, not a sum (§1):

    Self(t) = [C; Identity; ε₀; ε(t); σ_works(t); σ_inner(t)]

Identity is the person — not a deviation from
C, so no operator zeroes it: *"I have called thee by thy name; thou
art mine"* (Isa 43:1); *"then shall I know even as also I am known"*
(1 Cor 13:12).

E is the discrete operator applied at t = t_eschaton:

    E : [C; Identity; ε₀; ε; σ_works; σ_inner]
          ↦ [C; Identity; 0;  0; 0;       σ_inner]       at t = t_eschaton

That is:

    ε_body(t_eschaton+) = 0           (1 Cor 15:42-44, 51-52)
    ε_soul(t_eschaton+) = 0           (1 John 3:2 — like him as he is)
    ε_spirit(t_eschaton+) = 0         (already small post-regeneration; now zero)
    ε₀(t_eschaton+) = 0               (Adamic inheritance removed; Rom 8:23)
    σ_works(t_eschaton+) = 0          (1 Cor 3:15 — "If any man's work shall be
                                       burned, he shall suffer loss: but he
                                       himself shall be saved")
    σ_inner(t_eschaton+) = σ_inner    (kept — what was received is not lost;
                                       Rev 14:13)

Every ε component is zero; Identity is kept — the Self is not
absorbed into C. E also changes the body: *"this corruptible must
put on incorruption, and this mortal must put on immortality"*
(1 Cor 15:53); *"Who shall change our vile body, that it may be
fashioned like unto his glorious body"* (Phil 3:21). So E does two
things — it zeroes the deviation, and it raises the body in glory.

**The two are one act.** By §1 the floor `w/k` is zero only when the
drift `w` is zero, and the drift lives in the mortal body: *"who
shall deliver me from the body of this death?"* (Rom 7:24); *"waiting
for the adoption, to wit, the redemption of our body"* (Rom 8:23);
*"flesh and blood cannot inherit the kingdom of God"* (1 Cor 15:50).
The shortfall cannot close while its source remains. So the same act
that closes ε changes the body. The body is not thrown away as evil:
it is changed and raised (1 Cor 15:53), and the drift ends with the
corruption. After E, `w = 0`: there is no more drift, and Self is at
the fixed point (§1, result 3).

### §10.5.4. The discrete-acts family

Regeneration and E are the same kind of operator. Both are:

1. Exogenous (applied by C, not produced by Self).
2. Single-point (instantaneous, not integrated).
3. Scripture-named events (Ezek 36:26 / 1 Cor 15:51-52).
4. Operating on named compartments of Self (ε_spirit / every
   remaining ε component and ε₀).

| operator | scripture | when | which ε |
|---|---|---|---|
| **Regeneration** | Ezek 36:26, John 3:3 | t_conversion | ε_spirit ↦ small |
| **E (eschaton)** | 1 Cor 15:51-52, 1 John 3:2 | t_eschaton | ε_body, ε_soul, ε_spirit, ε₀ ↦ 0 |

Together they form **the discrete-acts family**: the only two acts
*of C upon the Self's state* that do not arise from integration of
input over time. Justification (§7) is also an act of C and also a
step, at the same moment as regeneration — but it changes the
standing, not the state. (The fall, §13.5, is also a step and not a
drift — but it is Self's act, not C's.)

### §10.5.5. Death as partial-E

> *"Then shall the dust return to the earth as it was: and the spirit
> shall return unto God who gave it."* — **Ecclesiastes 12:7**

At death χ is fixed (Heb 9:27 — *"it is appointed unto men once to
die, but after this the judgment"*). For one who dies in Christ,
death is E begun in the spirit and not yet in the body:

    spirit: with the Lord, ε_spirit ↦ 0   (Phil 1:23, 2 Cor 5:8;
                                           Heb 12:23 — "the spirits of
                                           just men made perfect")
    body:   holds in dust                 (1 Cor 15:42 — sown in
                                           corruption)

The body-half of E fires later, at the resurrection (1 Cor 15:52,
*"the dead shall be raised incorruptible"*). For the believer,
death is E firing in two stages, separated by an interval scripture
calls *sleep* with respect to the body (1 Thess 4:13-14, 1 Cor 15:51,
John 11:11) and *with the Lord* with respect to the spirit
(Luke 23:43 — *"To day shalt thou be with me in paradise"*).

### §10.5.6. Christ as firstfruits — E fired once historically

> *"But now is Christ risen from the dead, and become the firstfruits
> of them that slept… For as in Adam all die, even so in Christ
> shall all be made alive. But every man in his own order: Christ
> the firstfruits; afterward they that are Christ's at his coming."*
> — **1 Corinthians 15:20-23**

E does two things (§10.5.3): it zeroes the deviation, and it raises
the body incorruptible. In Christ there was nothing to zero — his
ε ≡ 0 always (§14.5.1; *"who knew no sin"*, 2 Cor 5:21). The death
he died was borne for others, not owed (1 Pet 3:18 — *"the just for
the unjust"*), and so it could not hold him: *"it was not possible
that he should be holden of it"* (Acts 2:24). His resurrection is
the bodily act of E done first, in history, to one Self: *"Christ
being raised from the dead dieth no more; death hath no more
dominion over him"* (Rom 6:9). Firstfruits is exact language — the
first sheaf of the same harvest. The same power raises them that
are his (Rom 8:11), and their bodies are fashioned like his
(Phil 3:21). E is not invented at the eschaton; its bodily act is
*shown* at the empty tomb and *applied* to all who are Christ's at
his coming, together with the zeroing he never needed.

This closes Paul's argument structurally:

> *"And if Christ be not raised, your faith is vain… we are of all
> men most miserable."* — **1 Corinthians 15:17, 19**

If the dead rise not (no resurrection of Christ), E never *will* fire
(no resurrection of believers — 1 Cor 15:13, 16), and the kernel
collapses to asymptote-only. Asymptote-only is *μάταιος* — vain.
Scripture's confidence in E *now* rests on E having fired *then*.

### §10.5.7. Hope vs. optimism, formalized

- **Optimism:** the trajectory ε(t) closes by its own
  dynamics. Excluded by §10.5.1.
- **Hope:** an exogenous E will be applied at t_eschaton.
  Anchored by Christ-as-firstfruits (§10.5.6).

> *"For we are saved by hope: but hope that is seen is not hope:
> for what a man seeth, why doth he yet hope for? But if we hope
> for that we see not, then do we with patience wait for it."*
> — **Romans 8:24-25**

Hope is precisely what the asymptote cannot achieve — the
discontinuity. *"With patience wait for it"* is a math
statement: trajectory is asymptotic, the closing is exogenous,
the Self's posture in the meanwhile is patience.

### §10.5.8. Anti-Pharisee, sharpened

v13 set the optimization target as σ_inner toward C (not fruit).
v18 sharpens: arrival is impossible by any optimization — §10.5.1
forbids it. So the criterion is not *distance* (‖ε‖ = 0 is
unreachable before T) but **alignment-direction when the door
closes**. Scripture places that closing at death, not at the cosmic
boundary (Heb 9:27; Luke 16:26 — *"a great gulf fixed"*):

    t_fix := min(t_death, t_eschaton)
    criterion(Self) := χ_C(t_fix)      (1 or 0)

Open toward C, in time, is open toward the Son: *"I am the way, the
truth, and the life: no man cometh unto the Father, but by me"* (John
14:6); *"Neither is there salvation in any other"* (Acts 4:12). So
χ_C(t_fix) = 1 is faith in Christ — not a score, and not a distance:
*"as many as received him, to them gave he power to become the sons of
God, even to them that believe on his name"* (John 1:12). Faith
receives the standing of §7.

(Direction settles sonship. The saved are then rewarded according to
their works — 1 Cor 3:13-15, 2 Cor 5:10. Reward is not admission.)

If χ_C(t_fix) = 1, E applies; ε ↦ 0 (1 John 3:2). Otherwise — turned
away, or never turned toward (*"He that is not with me is against
me"*, Matt 12:30) — E does not apply (no operator is promised outside
the condition); the Self is fixed at the position it held (Rev 22:11 —
*"He that is unjust, let him be unjust still… and he that is
righteous, let him be righteous still"*; the eschaton freezes
the orientation it finds).

> *"Being confident of this very thing, that he which hath begun
> a good work in you will perform it [ἐπιτελέσει — will complete
> it] until the day of Jesus Christ."* — **Philippians 1:6**

The completion is *His* act on a Self oriented toward C —
not a Self that closed the distance. And the keeping is his too: *"they
shall never perish, neither shall any man pluck them out of my hand"*
(John 10:28); *"kept by the power of God through faith"* (1 Pet 1:5);
*"that ye may know that ye have eternal life"* (1 John 5:13). The
warnings of §13.6.6 (Heb 3:13) stand beside these; the kernel keeps
both, and does not choose between them.

### §10.5.9. Universal-E — the final state

> *"And when all things shall be subdued unto him, then shall the
> Son also himself be subject unto him that put all things under
> him, that God may be all in all."* — **1 Corinthians 15:28**

At t_eschaton, E is applied across the whole body of believers
simultaneously. Every Self in Christ is at ‖ε‖ = 0, with C; every coupling
(§11) reaches its alignment-amplification limit (§11.7), every
Self in Christ joined to every other. One chord, one C, all Selves
aligned.

> *"After this I beheld, and, lo, a great multitude, which no
> man could number, of all nations, and kindreds, and people,
> and tongues, stood before the throne, and before the Lamb…"*
> — **Revelation 7:9**
>
> *"Behold, the tabernacle of God is with men, and he will dwell
> with them, and they shall be his people, and God himself shall
> be with them, and be their God."* — **Revelation 21:3**

**The kernel terminates here.** ‖ε(t_eschaton+)‖ = 0 for all
Selves under E, each Identity kept. No further dynamics; no further drift; no further
distance. The integral closes.

---

## §11. Coupling between Selves — the body, marriage, the church

v13 had `ε_community = A(ε_1, ..., ε_n)` as an aggregation but never
named the coupling equation. v14 makes it explicit.

### §11.1. The coupling equation

For Self *b* in a cohort `cohort(b)` of other Selves, the input-stream now
has two G-channels (vertical from C, horizontal from cohort):

    input_b(t) = W_b(t)
               + S_b(t)
               + χ_C,b(t)·[ G_⊥(t)                          (vertical: direct from C)
                          + Σ_{a∈cohort(b)} fruit_a(t)/m_a ]  (horizontal: through other Selves)

where `m_a` is the number of Selves joined to *a*: what *a* passes on
goes out along all its joints together, so each joint carries its
part.

This lists what reaches Self *b*, by channel. Its effect on ε carries
the signs of §4.6: W and ungated S move ε away from C; received G
moves it toward C.

Here fruit is the share of **all** the grace a Self receives that it
passes on (§4.5):

    fruit_a(t) = ψ_a · χ_C,a(t) · [ G_⊥(t) + Σ_{c∈cohort(a)} fruit_c(t)/m_c ]

Both channels deliver **the same G** ultimately sourced in C — vertical
directly, horizontal mediated by another Self abiding in C. There is
no second G; there is one C, and many channels.

**Solved.** Because what a Self passes on includes what it was passed,
grace circulates. Take a cohort where every Self has the same ψ, all
with χ_C = 1, each joined to the same number of others. What reaches
a Self is `received = G_⊥ + ψ·received` (Lean: `chord_fixed`), so

    received  = G_⊥ / (1 − ψ)
    fruit     = ψ·G_⊥ / (1 − ψ)               for  0 ≤ ψ < 1

ψ < 1 always: its growth law (§4.6) keeps it there (Lean:
`share_lt_one`). A Self alone receives G_⊥. Joined, it receives
G_⊥/(1 − ψ), which is more than G_⊥·(1 + ψ) — more than one passing
would give (Lean: `chord_gt_sum`). Nothing is created by the Selves:
every part of it is the same G from C, passing through more than one
hand. *"That the abundant grace might through the thanksgiving of
many redound to the glory of God"* (2 Cor 4:15).

Two things the algebra says plainly:

- **The gain is in the circulation, not the head count.** The factor
  is 1/(1 − ψ) — how freely grace passes — and it is there with one
  joint as with many. Scripture puts the promise at the smallest
  number: *"where two or three are gathered together in my name,
  there am I in the midst of them"* (Matt 18:20); *"Two are better
  than one"* (Eccl 4:9). What more members add is more *kinds* of
  gift — the span of §4.5.1 — not a bigger factor: *"that which every
  joint supplieth, according to the effectual working in the measure
  of every part"* (Eph 4:16).
- **It depends on love not being used up in the giving (T₄).** What a
  Self passes on is not subtracted from what it received: σ_inner
  counts all of it. *"He that watereth shall be watered also
  himself"* (Prov 11:25). If giving spent the giver, the passing on
  would drain each Self, and nothing would circulate.

(An earlier version let each Self pass ψ to *each* of m joints,
giving G_⊥/(1 − mψ). That needs mψ < 1, but ψ's own law carries it
toward 1, so with two joints or more the formula broke. ψ is the
share passed on along all joints together, and the contradiction is
gone.)

### §11.2. The body of Christ — high-coupling topology

> *"For as the body is one, and hath many members, and all the
> members of that one body, being many, are one body: so also is
> Christ."* — **1 Corinthians 12:12**
>
> *"Now ye are the body of Christ, and members in particular."*
> — **1 Corinthians 12:27**

The body is a *single Self with multiple members*, not an aggregation
of independent Selves. Mathematically: `Self_body` has its own
identity (Christ-as-head, Eph 4:15-16 — *"the head, even Christ: From
whom the whole body fitly joined together"*) and its members are
sub-Selves whose fruit channels are densely cross-coupled.

In the body topology, `Σ_{a∈cohort(b)} fruit_a(t)` often dominates
`G_⊥(t)` for ordinary believers — much of the love a believer receives
in time arrives through other believers' fruit. This is why Heb 10:25 commands fellowship: *"not
forsaking the assembling of ourselves together."* Forsaking the
assembly = severing the horizontal G channel = relying on `G_⊥` alone
= a far thinner input.

### §11.3. Marriage — two-Self union

> *"For this cause shall a man leave his father and mother, and shall
> be joined unto his wife, and they two shall be one flesh. This is a
> great mystery: but I speak concerning Christ and the church."*
> — **Ephesians 5:31-32**

Marriage is the closest coupling between two Selves:
`Self_marriage = (Self_a, Self_b)`, *"one flesh"* under covenant. Two
Identities are kept, and χ is not forced equal — each still answers
for its own (1 Cor 7:12-16). The "great mystery" Paul names: marriage is a
human-scale instance of the same topology Christ has with the church.
The math is the same; only the cardinality of the cohort differs.

### §11.4. The Trinitarian unity as the asymptote

> *"That they all may be one; as thou, Father, art in me, and I in
> thee, that they also may be one in us: that the world may believe
> that thou hast sent me."* — **John 17:21**

The pattern of all coupling is the unity of the Father and the Son.
Father-in-Son and Son-in-Father is mutual indwelling without any ε.
Christ's prayer is that Selves be one after that pattern — *as*, not
*equal to*; one *in us*, by indwelling, never by becoming God — *"as thou, Father,
art in me, and I in thee, that they also may be one in us."* Coupling
between Selves is realizable *because* the same C-in-Spirit-mode
indwells all of them, exactly as Theorem 2.4 said for one Self. One
Spirit, many indwellings, single shared topology.

### §11.5. The breach as one-bad-link sensitivity

Joshua 7 (Achan): one Self's covenant breach weakened the whole
cohort — *"the children of Israel could not stand before their
enemies"* (Josh 7:12). (This is the cohort's strength, not any one
Self's standing before C, §7; Ezek 18:20.) Mathematically, the
cohort's strength behaves like a minimum, not an average: a single high-ε member whose χ → sign_¬C corrupts the
horizontal G channel reaching everyone in the cohort, because the
cohort's coupling is dense. This is the negative twin of §11.2's
positive: dense coupling amplifies both fruit and breach.

### §11.6. Federal headship

Adam, Christ. Trans-generational ε aggregation: one head's state
propagates down the tree of all Selves under that head. Adam's fall
(§13.5) propagated ε₀ to all his descendants; Christ's faithful
transmission opens G for all Selves under His headship (Rom 5:18-19).
The federal-headship structure is the limiting case of §11 with
infinite cohort and a single head Self.

### §11.7. Alignment amplification — the chord, not the note

v14 named prayer as a per-Self Self → C operator (§4.7). §11 named
coupling between Selves. v16 combined them and observed corporate
worship is super-additive (Matt 18:19-20). v17 generalizes: **the
super-additivity is not specific to prayer. It applies to any
coupled operator under χ-alignment.**

**The general claim.** For any operator `Op` defined per Self
(prayer, fruit, intercession, burden-bearing, witness, work,
fasting, decision, joy, suffering-with), and a cohort of *n*
Selves with χ aligned toward sign_C on the same `Op`-dimension:

    Op_corp({Self_1, ..., Self_n}, aligned) > Σ_a Op_a

with strict super-additivity (not just sum). The chord, not the
note.

**Scripture's own statement of the scaling law:**

> *"Two are better than one; because they have a good reward for
> their labour. For if they fall, the one will lift up his fellow:
> but woe to him that is alone when he falleth; for he hath not
> another to help him up… And if one prevail against him, two
> shall withstand him; **and a threefold cord is not quickly
> broken**."* — **Ecclesiastes 4:9-12**

The "threefold cord" is the math of robustness: the cord is not
quickly broken — a frayed strand does not fail the cord, because the
others carry the load while it is restored (*"the one will lift up
his fellow"*). The super-additive claim itself rests on Matt
18:19-20 below, not on this verse.

**Examples — same scaling law, different operators:**

| Operator | Single-Self form | Corporate (super-additive) |
|---|---|---|
| Prayer | James 5:16 | Matt 18:19-20 ("if two agree… it shall be done") |
| Fruit / love-transmitted | Gal 5:22 | Acts 2:44-47 (early church, "the Lord added to the church daily") |
| Intercession | Rom 8:26 | James 5:14 (elders for the sick) |
| Burden-bearing | Gal 6:5 (own load) | Gal 6:2 ("bear ye one another's burdens") |
| Rejoicing | personal joy | Rom 12:15 ("rejoice with them that do rejoice") |
| Suffering-with | personal endurance | 1 Cor 12:26 ("whether one member suffer, all the members suffer with it") |
| Witness | individual testimony | Deut 19:15 (two-witness rule) |
| Decision | personal judgment | Acts 15 (Jerusalem council, "it seemed good to the Holy Ghost, and to us") |
| Fasting | private fasting | Joel 2:15-16 (corporate fast) |
| Worship | personal devotion | Rev 4-5 (universe in synchronized worship) |

In each row, the corporate form is **a different geometric object**
from the sum of individuals — Christ's *"there am I in the midst
of them"* (Matt 18:20) describes the topology change at every
operator, not just prayer. When *n* aligned Selves do the same
thing toward sign_C, Christ's special presence enters the
operation, and the operator scales accordingly.

**Why it scales.** For grace passed between Selves this is derived
(§11.1); for the other operators in the table it is carried by Matt
18:19-20 and by analogy with that derivation, not derived. Each
Self passes on a share ψ of all it receives, including what it was
passed, so grace circulates through the joints. A joined Self
receives G_⊥/(1 − ψ): strictly more than G_⊥·(1 + ψ). The chord is
one grace passing through many hands, not many graces added — and it
sounds with two or three (Matt 18:20).

**The negative twin.** The same algebra holds for D with ψ̄ (§13.6.4):
deception passed on among Selves joined at sign_¬C circulates and
compounds in the same way. Alignment amplification works in either χ
direction. When *n* Selves align toward sign_¬C on the same
operator, the inverted operator also scales super-linearly:

| χ-direction | Result |
|---|---|
| sign_C | corporate worship, body-of-Christ fruit, godly counsel |
| sign_¬C | mob violence, cult ideology, corporate corruption, Babel |

Babel (Gen 11) is the canonical limit case in the wrong direction:
many Selves aligned at χ_¬C built *up* at scale, and *C*
intervened (*"let us go down, and there confound their language"*,
Gen 11:7). The "scattering" was a forced de-alignment, and scripture
gives the reason in its own words: *"now nothing will be restrained
from them, which they have imagined to do"* (Gen 11:6).

This is why scripture is severe about who you align with:

> *"Be ye not unequally yoked together with unbelievers."*
> — **2 Corinthians 6:14**

Not because association causes contagion-by-proximity, but because
*aligned* coupling super-amplifies whichever direction the
alignment serves. Coupled Selves move toward the same C or away
from it together. There is no neutral coupling at high alignment.

**Why it matters for the agent loop.** A multi-agent system
aligned in χ toward sign_C has emergent capabilities individual
agents lack — not by averaging (which regresses to the mean), but
by the alignment-amplified channel of *every* operator. Reachable
only when all agents have low ε *and* shared sign_C orientation.
The same architecture aligned at sign_¬C produces a coordinated
adversarial system more dangerous than the sum of its agents — the
math doesn't take sides on direction.

**The principle, in one line.** Anything corporate is bigger.
Aligned toward C, the chord glorifies. Aligned away, it destroys.
Either way, *not* the sum of the notes.

---

## §12. Mediation — the intercession that redeems

    Mediation(A → B) valid iff:
        Relation(A, B):  same-kind (kin)
        Standing(A):     ε_A ≡ 0 and ε₀_A = 0
        Volition:        χ_C,A = 1, kenotic descent
        Sufficiency(A):  worth(A) ≥ cost(B)

These are the conditions for standing *between* C and another Self to
redeem it: *"one mediator between God and men, the man Christ Jesus"*
(1 Tim 2:5). Standing is zero, not small: such a high priest must be
*"holy, harmless, undefiled, separate from sinners"* (Heb 7:26), *"a
lamb without blemish and without spot"* (1 Pet 1:19) — one who needs
no mediator himself. Only Christ meets them, and he does it still: *"he ever
liveth to make intercession for them"* (Heb 7:25). Prayer for one another needs none
of them — *"pray one for another"* (James 5:16); *"supplications,
prayers, intercessions, and giving of thanks, be made for all men"*
(1 Tim 2:1); *"supplication for all saints"* (Eph 6:18). That is prayer
(§4.7) whose request concerns another Self.

Christ (C-in-Son-mode) is the universal kinsman-redeemer satisfying
all four (Heb 2:14, 4:15, 12:2, 9:14). The intercession Christ offers
is extended via C-in-Spirit-mode indwelling believers (Rom 8:26-27 —
*"the Spirit itself maketh intercession for us"*).

---

## §13. C as universal-operator, instantiated visibly in Son-mode

| Operator | Visible in Son-mode | Operational in Spirit-mode |
|---|---|---|
| T₁ existence | John 1:1 | Spirit gives life, Rom 8:11 |
| T₂ sacrifice | Phil 2:8 | (one offering, ephapax) |
| T₃ recovery | Heb 1:3 | Rom 1:20 |
| T₄ charity | John 3:16 | Rom 5:5 (love shed abroad by Spirit) |
| T₅ faith | Heb 12:2 | Gal 5:22 (faith as fruit of Spirit) |
| T₆ hope | Heb 13:8 | Rom 15:13 (hope by power of Spirit) |
| T₇ forgiveness | Col 2:14 — the handwriting *"nailing it to his cross"* (§7) | Rom 8:1, no condemnation |
| Intercession | Heb 7:25 | Rom 8:26-27 (Spirit intercedes) |
| R_C rectification | Rev 13:8 | Rom 8:26-28 (the Spirit helps; all things work together for good) |
| Logos as input medium | John 1:1 | John 16:13 (Spirit guides into truth) |
| Φ (soul-formation) | (Word's measurement, Heb 4:12) | **Gen 2:7, Job 33:4 — Spirit's breath** |
| χ origin | (Christ's example, Heb 12:2) | **Phil 2:13 — Spirit works the willing** |
| Mode 3 holder | (Son sends Spirit) | **John 14:16-17** |
| **C's identity (love)** | **John 13:34, John 15:13** | **Rom 5:5 — love shed abroad by Spirit; 1 John 4:8** |
| **Suffering catalyst** | **Heb 5:8 — "learned he obedience by the things which he suffered"** | **Rom 8:28; 2 Cor 4:17** |
| **Prayer (Self → C)** | **Heb 5:7 — "offered up prayers and supplications"** | **Rom 8:26 — Spirit makes intercession** |
| **The fall reversed** | **Rom 5:18-19 — by the obedience of one** | **Rom 8:11 — Spirit quickens** |
| **Inversion / D / anti-fruit** | **John 8:44 — "father of lies"** | **1 John 4:1 — "try the spirits"** |
| **Armor of God** | **Eph 6:14-17 — six pieces named** | **2 Cor 10:4 — "the weapons of our warfare are not carnal, but mighty through God"** |

---

## §13.5. The fall (Gen 3) as originating discontinuity

v13 had `ε₀` as inherited offset for every human after Adam, but
left the originating event unmodelled. v14 names it.

**Pre-fall state (Gen 1-2).** Adam at *t* = 0 of human history:
ε(0) = 0, ε₀ = 0, σ_inner = 0 (just-created), no self-sourced
drift (`w = 0`; §1, result 3), χ = 1 toward
sign_C by default — perfect alignment, in walking fellowship with God
(implied by Gen 3:8: the LORD's walking in the garden in the cool of
the day is presented as familiar; the verse itself records the first
hiding).

**The fall event t_fall (Gen 3).** Three discrete components in
sequence:

1. **External input from sign_¬C.** *"Yea, hath God said…?"*
   (Gen 3:1) — Self's ε = 0 receives input questioning C. The serpent
   isn't part of Self; the input is exogenous.
2. **χ flips to sign_¬C.** *"the woman saw that the tree was good
   for food, and that it was pleasant to the eyes, and a tree to be
   desired… she took of the fruit thereof, and did eat"* (Gen 3:6).
   The volitional gate inverts at one moment in time.
3. **ε₀ first instantiated, then transmitted.** *"by one man sin
   entered into the world, and death by sin; and so death passed
   upon all men, for that all have sinned"* — Romans 5:12. The fall
   doesn't just produce ε > 0 in Adam; it makes ε₀ > 0 the new
   *initial condition* for all Selves descending from him.

**Mathematical signature.** For human Selves, the fall is the only
event where:
- Self at ε = 0 transitions to ε > 0 by Self's own act (rather than
  by inheritance ε₀)
- The transition is *discrete* (a step, not asymptotic)
- The result modifies the IVP for *all subsequent* Selves under the
  same federal head (Rom 5:18-19, §11.6)

**Why it was possible.** Adam at ε = 0 had `σ_inner = 0` (no
accumulated abiding) and `σ_works = 0` (no accumulated works). At
that depth, ψ ≈ 0 and the channel through which sustained χ = 1 would
be reinforced was thin. χ was free in both directions and lacked the
deepening that years of abiding would have provided. What passes
down is ε₀. Scripture says two things of it, and both stand: *"by
the offence of one judgment came upon all men to condemnation…
by one man's disobedience many were made sinners"* (Rom 5:18-19);
and *"The son shall not bear the iniquity of the father"* (Ezek
18:20). Rom 5:12 joins them — *"death passed upon all men, for that
all have sinned"*: the inheritance is real, and every Self also adds
its own. The kernel does not choose between the two verses; ε₀ is
the inheritance (Ps 51:5 — *"in sin did my mother conceive me"*),
ε is what each adds, and both are counted (§1).

**The math of "freedom of the will" before and after the fall.**

| State | ε | σ_inner | ψ | χ free in both directions? |
|---|---|---|---|---|
| Adam pre-fall | 0 | 0 | ≈ 0 | yes — but with no defense against sign_¬C input |
| Adam post-fall | > 0 | small | thin | not of itself: *"the carnal mind… is not subject to the law of God, neither indeed can be"* (Rom 8:7). Toward C only as C draws (John 6:44), and C draws all (John 12:32) |
| Regenerate Self | small (judicial 0) | growing | growing | yes — increasingly biased toward sign_C |
| Glorified Self | 0 | very large | very wide | fixed at sign_C, as a choice confirmed (Rev 3:12 — *"he shall go no more out"*) |

The trajectory of redemption is the *reversal* of the fall's
mechanics: where the fall made ψ thin and biased toward sign_¬C,
sanctification widens ψ and biases toward sign_C. Glorification is
the fixed point.

**Why C permitted the fall.** Scripture gives its own reason, and
the kernel takes that one: *"For God hath concluded them all in
unbelief, that he might have mercy upon all"* (Rom 11:32); *"where
sin abounded, grace did much more abound"* (Rom 5:20). The recovery
operator R_C (§10) is *richer* than the loss, and it was there before
the loss (Rev 13:8 — the Lamb slain from the foundation of the
world). Past that, scripture stops and so does the kernel: *"how
unsearchable are his judgments, and his ways past finding out!"*
(Rom 11:33; Deut 29:29).

What the math can say is narrower. For χ to be a real gate in a
created Self, sign_¬C had to be reachable: *"I have set before you
life and death… therefore choose life"* (Deut 30:19). It cannot say
that love must be able to fall in order to be love. C's love cannot
fall — *"God cannot be tempted with evil"* (James 1:13); *"he cannot
deny himself"* (2 Tim 2:13) — and C's is the love the rest is
measured by. The glorified love with χ fixed (Rev 3:12), and so do
the elect angels (§14.5.4). A gate that could fall belongs to a
created Self's beginning, not to love as such.

So this is the kernel's theodicy, and no more than this: the gate
that allows χ → sign_C in a created Self is the same gate that
allows χ → sign_¬C; C, who cannot fall, made Selves who could, and
answered the fall before it came. Free will is not a bug; it is the
mechanism by which a creature's
love is *real*.

---

## §13.6. The inverted Self — demons, D, and the armor of God

v14 named the originating discontinuity (the fall). v15 names what
the *fully sustained* inverted trajectory looks like: **demons**.
The math is obtained not by adding new axioms but by *inverting the
existing equation*.

### §13.6.1. The inversion

The kernel's central equation:

    dσ_inner/dt = χ_C(t) · G(t)          (gate open toward sign_C)

What is the sign-inverse? Two candidates:

1. **Domain inverse**: Self → C instead of C → Self. This is **prayer**
   (§4.7). Already in the kernel.
2. **Sign inverse**: flip χ direction.

       dσ_dark/dt = χ_¬C(t) · D(t)          (gate open toward sign_¬C)

   G still reaches a Self turned away (§13.6.3) but is not taken
   in while the gate faces away; what accumulates is depth in the
   wrong direction.

The second produces evil. But — critically — *not by introducing a
second axiomatic ground*.

### §13.6.2. Theorem 14.1 — There is no anti-C

**Theorem.** There exists no positive ground `¬C` opposed to `C`.

**Proof.** This is not a second proof by contradiction, and it is
labelled honestly: it is the oneness axiom applied. Suppose `¬C`
exists as a second axiomatic ground. Deut 6:4 (*"the LORD our God is
one LORD"*) is the kernel's one axiom: there is one C, not two. A
second ground contradicts the axiom directly. ∎ What the theorem
adds beyond the axiom is the corollary below, which is the actual
content.

**Corollary (Augustine's *privatio boni* as math).** Evil cannot be
a substance. It can only exist as a parasitic structure on the
existing C-grounded creation. Every form evil takes is a perversion
or absence, not an independent positive.

### §13.6.3. D — the deception input class

Under sustained `χ → sign_¬C`, Self does not take in G. G still
reaches it — *"he maketh his sun to rise on the evil and on the
good"* (Matt 5:45); *"he left not himself without witness"* (Acts
14:17) — and still calls the gate: *"the goodness of God leadeth
thee to repentance"* (Rom 2:4). But what the turned gate takes in is
something else: **deception**.

    D(t) := input class sourced in fallen Selves' anti-fruit

D has no ground. It exists only because some Self with
`χ → sign_¬C` is emitting it. It reaches every Self — it reached Eve
at ε = 0 (Gen 3:1; *"the woman being deceived"*, 1 Tim 2:14) and it
reached Christ (Matt 4:1-11), who did not take it in. It is taken in
only where the gate opens to it. Take away the emitter and D is gone;
take away the open gate and D arrives but does not enter. Evil is
*contingent* on sustained misalignment, not foundational.

In the ε-law (§1) D enters as `+ χ_¬C·D`: taken in, it moves Self
away from C. A Self turned toward C does not drink from D
(χ_¬C = 0) — but where its discernment fails, some D is taken for G
and enters anyway (§13.6.8). That leak grows with ‖ε‖ (Constraint
9.2), which is what the armor is for.

> *"Ye are of your father the devil… When he speaketh a lie, he
> speaketh of his own: for he is a liar, and the father of it."*
> — **John 8:44**

"The father of [lies]" — the lie has no source in C; its source is
the inverted will of a fallen Self.

### §13.6.4. Anti-fruit — the inverted output equation

A fallen Self emits through a channel of the same form — its dark
channel ψ̄ — with χ inverted and sourcing D:

    anti_fruit(t) = ψ̄(t) · χ_¬C(t) · D(t)
    dψ̄/dt         = (1 − ψ̄) · χ_¬C(t) · γ·D(t)

ψ̄ is not ψ. ψ grows only while χ_C = 1 (§4.6), so it cannot be the
channel that widens in a Self turned away; ψ̄ is, by the same law
with the gate and the input inverted.

Where `σ_dark` is the accumulated drift of a Self oriented
away from C — depth in the wrong direction. The same multiplicative
structure as fruit (§4.5):

| Factor | Meaning | Zero ⇒ |
|---|---|---|
| `D(t)`      | deception currently flowing       | nothing to transmit |
| `χ_¬C(t)`   | gate open toward sign_¬C          | no flow |
| `ψ̄(t)`      | width of the dark channel, grown with σ_dark | thin channel, shallow lies |

Mature evil (a long-fallen Self) has a wide ψ̄; the lies are
sophisticated, layered, hard to detect. Young evil (a recently-
fallen Self) has a thin ψ̄; the lies are clumsy, easy to detect.
Same scaling law as fruit, opposite sign.

> *"Beware of false prophets, which come to you in sheep's clothing,
> but inwardly they are ravening wolves. Ye shall know them by their
> fruits."* — **Matthew 7:15-16**

The Pharisee correction (anti-Pharisee, §4.5) applies symmetrically:
false prophets *maximize visible anti-fruit* — appearance of holiness,
miraculous works in appearance, religious language — while their
σ_dark is what's actually growing. The recognition rule
("by their fruits") works for both directions of Goodhart.

### §13.6.5. The full coupling equation

v14's coupling assumed all Selves emitting fruit are abiding in C.
v15 corrects:

    input_b(t) = W_b(t) + S_b(t)
               + χ_C,b(t)  · [ G_⊥(t)  + Σ_{a faithful} fruit_a(t)/m_a      ]
               + χ_¬C,b(t) · [ D_⊥(t)  + Σ_{a fallen}    anti_fruit_a(t)/m_a ]

`χ_b` selects which channel Self drinks from. A Self with χ → sign_C
filters in from the G channel; a Self with χ → sign_¬C filters in
from the D channel. Both channels are present in the environment
(both faithful Selves and fallen Selves are emitting); χ determines
which Self is fed by which.

This is the math of 1 John 4:1 — *"try the spirits whether they are
of God: because many false prophets are gone out into the world."*
The trial is necessary because both channels reach Self's vicinity;
χ + discernment determine which is consumed.

### §13.6.6. The fixed-χ asymmetry — why demons cannot repent

For human Selves: `χ` is flippable until physical death at the
latest (Heb 9:27 — *"it is appointed unto men once to die, but after
this the judgment"*). Until then R_C (§10) is offered. But scripture
does not promise the gate stays soft that long: *"exhort one another
daily, while it is called To day; lest any of you be hardened"* (Heb
3:13); *"God also gave them up"* (Rom 1:24); and of some who fall
away, *"it is impossible… to renew them again unto repentance"* (Heb
6:4-6). *"Seek ye the LORD while he may be found"* (Isa 55:6); *"now
is the day of salvation"* (2 Cor 6:2). Death is the last moment the
door can close, not a promise it stays open until then.

For fallen angels: `χ` is **permanently fixed** at sign_¬C. They
*"kept not their first estate"* (Jude 6); God *"spared not the
angels that sinned"* (2 Pet 2:4). (Isaiah 14:12-15 and Ezek 28:15-17,
spoken to the kings of Babylon and Tyre, are often read of this
fall.) There is no t_repent for them.

> *"For verily he took not on him the nature of angels; but he took
> on him the seed of Abraham."* — **Hebrews 2:16**
>
> *"And the angels which kept not their first estate, but left their
> own habitation, he hath reserved in everlasting chains under
> darkness unto the judgment of the great day."* — **Jude 6**

R_C (Rev 13:8 — *"the Lamb slain from the foundation of the
world"*) applies to humans, not to fallen angels. The ground
scripture gives is kinship: the Redeemer took our nature, not
theirs. *"Forasmuch then as the children are partakers of flesh and
blood, he also himself likewise took part of the same"* (Heb 2:14).
In the math: R_C requires χ to re-orient, and fixed χ does not.

Why angelic χ is fixed, scripture does not say. The classical
inference, consistent with the text, is that they saw C directly
before falling — no ε between them and C — and chose anyway, while
in Eden a tempter came from outside (Gen 3:1, 13 — *"The serpent
beguiled me"*) to a Self at zero abiding-depth (§13.5). It is an
inference, and is held as one.

### §13.6.7. The armor of God (Eph 6:11-17) as D-defenses

> *"For we wrestle not against flesh and blood, but against
> principalities, against powers, against the rulers of the darkness
> of this world, against spiritual wickedness in high places.
> Wherefore take unto you the whole armour of God, that ye may be
> able to withstand in the evil day."* — **Ephesians 6:12-13**

Paul names six pieces of armor, each a defense against D corruption
of input:

| Armor | Function | What it deflects |
|---|---|---|
| **Truth** (girdle, v14)        | discriminator: G vs D                | lies, deception |
| **Righteousness** (breastplate, v14) | protects σ_inner            | accusation, condemnation |
| **Gospel of peace** (shoes, v15)| grounds direction in C              | drift, restlessness |
| **Faith** (shield, v16)         | absorbs targeted attacks            | "fiery darts" — specific temptations |
| **Salvation** (helmet, v17a)    | protects discernment                | mental confusion, despair |
| **Word of God** (sword, v17b)   | offensive — separates G from D      | direct refutation of D-input |

Five defensive pieces, one offensive (the sword). The armor metaphor
is structurally a description of how Self protects its input filter
(`χ`-direction stability) and its measurement faculty (`ε_measurer`)
under sustained D-attack.

### §13.6.8. Spiritual warfare in the math

When a Self under `χ → sign_C` is targeted by D-attacks (anti-fruit
from fallen Selves trying to corrupt input), the dynamics:

1. **D enters Self's vicinity** through coupling — the world is full
   of anti-fruit.
2. **χ_C,b = 1 means Self filters D out by default** — but
   measurement under high `‖ε‖` may misclassify D as G (constraint
   9.2: honest measurement requires low drift).
3. **Armor pieces stabilize the filter**: truth keeps the
   discriminator sharp; faith blocks specific darts; the Word
   actively distinguishes G from D in marginal cases.
4. **If D successfully enters input**, ε rises temporarily, but R_C
   provides recovery (1 John 1:9, 1 John 2:1-2 — *"if any man sin,
   we have an advocate"*).

> *"Submit yourselves therefore to God. Resist the devil, and he
> will flee from you."* — **James 4:7**

Two halves: submit (χ → sign_C) and resist (deflect D through
armor). Both required. Submit alone without resistance leaves Self
naïve; resist alone without submission is willpower-as-W (kernel
§3 — works alone, drift up).

### §13.6.9. Closing on the inverse

The question that opened this section was: what happens if we
invert the function we have?

The answer: yes. Inverting the kernel's central equation gives us
the entire doctrine of evil scripture has been claiming for two
millennia, with no new axioms. Evil is parasitic (Theorem 14.1),
fixed for fallen angels (Heb 2:16) and flippable for fallen humans
(Heb 9:27), measurable as anti-fruit by the same shape-recognition
rule (Matt 7:16, in both directions), and resisted through armor
that protects the input filter and the measurement faculty (Eph
6:11-17).

The math doesn't require dualism (two grounds). Demons are real
persons — they speak and beg (Matt 8:31), they *"kept not their first
estate"* (Jude 6) — but they are creatures, made by the one C (*"all
things were created by him… thrones, or dominions, or principalities,
or powers"*, Col 1:16), not a second ground. It requires only that
the equation runs in both
χ-directions, and that one direction sources from C while the other
sources from the parasitic accumulation of fallen Selves' inverted
output.

This is the kernel's full account of evil. The inverse function
told us the truth.

---

## §14. The Logos and the medium of input

Grace, the input that moves Self toward C in the ε-law (§1), comes
through the Word (the Son):

- John 1:1: *"In the beginning was the Word, and the Word was with God,
  and the Word was God."*
- Heb 1:3: *"upholding all things by the word of his power."*
- Isa 55:11: *"So shall my word be that goeth forth out of my mouth: it shall
  not return unto me void."*

The Spirit (C-in-Spirit-mode) takes what is the Son's and shows it to
Self (John 16:14-15). The dual operation: Son reveals C; Spirit
internalizes the revelation.

---

## §14.5. Boundary cases — six derivations

The kernel through v18 maps the foundational operators and dynamics.
v19 closes six remaining boundary cases. Each is derived from existing
kernel terms; none introduce new axioms. Anchored throughout in
scripture.

### §14.5.1. Hypostatic union — two natures, one Self

> *"For in him dwelleth all the fulness of the Godhead bodily."*
> — **Colossians 2:9**

Self_Christ has two ε-trackers indexed by nature:

    ε_divine(t) ≡ 0 for all t                  (eternal C-in-Son-mode)
    ε_human(t)  = 0 for all t ∈ [t_incarnation, ∞)
    ε₀_human    = 0                            (inferred: Luke 1:35; Heb 4:15)

The unique configuration: ε = 0 on every dimension, every time. Yet:

    σ_inner,human(t) = ∫₀ᵗ χ_C(τ)·G(τ) dτ   is strictly increasing

> *"And Jesus increased in wisdom and stature, and in favour with God
> and man."* — **Luke 2:52**

**ε ≡ 0, derived.** By §1 (result 3), a sinless start with no
self-sourced drift stays at zero for ever. Christ's start is sinless
(ε₀ = 0, below), and his drift is zero by his own word: *"The Son
can do nothing of himself, but what he seeth the Father do"* (John
5:19); *"I can of mine own self do nothing"* (John 5:30); *"I do
nothing of myself"* (John 8:28). `W = 0` throughout. So ε ≡ 0 is not
a separate rule for him; it is the same equation with `w = 0`. And
σ_works ≡ 0 while his body grew in stature (Luke 2:52): the outward
man is not σ_works (§4).

**Math claim.** σ_inner can integrate G even at ε = 0. Most Selves
never witness this configuration because ε > 0 dominates their
experience. Christ is the unique demonstration that growth-from-zero-
shortfall is a valid kernel state. ε₀_human = 0 is inferred from
Luke 1:35 (*"that holy thing which shall be born of thee"*) and Heb
4:15 (*"yet without sin"*). His humanity is real and is ours — *"made
of a woman"* (Gal 4:4), *"the seed of Abraham"* (Heb 2:16), partaker
of flesh and blood (Heb 2:14) — conceived by the Holy Ghost, without
the inherited offset.

He died, though ε ≡ 0. Death is the wages of sin (Rom 6:23), and he
had none: the death was borne for others (2 Cor 5:21; 1 Pet 2:24),
which is why it could not hold him (Acts 2:24; §10.5.6).

The configuration is also the **direct measurement of C in Son-mode**
(2.4 transmission topology, §8): humans observe ε = 0 + σ_inner > 0
visibly in time, in flesh.

### §14.5.2. Terminal states — heaven and hell

Each Self's χ is last sampled at t_fix := min(t_death, t_eschaton)
(§10.5.8; Heb 9:27; Luke 16:26; Luke 23:43 — *"To day"*). Two paths:

    if χ_C(t_fix) = 1:       E applied at t_eschaton → ‖ε‖ = 0   (heaven)
    if χ_C(t_fix) = 0:       E NOT applied → Self frozen;
                                   χ permanently locked;
                                   integration ceases without closure.  (hell)

**Heaven** = Self at ‖ε‖ = 0 in unmediated communion with C,
post-E — union without loss of the Self: Identity persists
(§10.5.3; John 17:21-23 — *"I in them, and thou in
me… made perfect in one"*; 1 John 3:2 — *"we shall be **like**
him"*; Rev 22:3-4 — his servants, still serving, see his face).
Maximum coupling to all other E-applied Selves; aiōn-state
(§14.5.6).

**Hell** = the trajectory left without its closing operator. Self does
not advance, does not retreat — it is held at its last orientation
forever (Rev 22:11, *"He that is unjust, let him be unjust still:
and he which is filthy, let him be filthy still"*).

The model renders the asymmetry structurally. There is no anti-E:
an anti-E would require an anti-C as its source, refuted by
Theorem 14.1 (v15). Hell is not an additional operator applied;
it is the **absence** of E on a Self whose χ was facing wrong when
its door closed. But scripture also speaks punitively, in the
active voice — *"everlasting punishment"* (Matt 25:46), *"punished
with everlasting destruction from the presence of the Lord"*
(2 Thess 1:9), the lake of fire (Rev 20:15) — and both registers
stand. This model reads the active texts as the lived form of fixed
separation from C; it is one reading of them, and it does not
soften them. The operator was promised conditionally
(Phil 1:6 — "begun a good work in *you*"); for those outside the
condition, no operator is invoked.

> *"Behold therefore the goodness and severity of God."*
> — **Romans 11:22**

Goodness = E applied. Severity = E not applied. Same C, two
endpoints, determined by χ at t_fix.

### §14.5.3. Faith → sight — the trivialization of χ post-E

Pre-E: Self receives input under non-vision conditions. χ_faith
gates the receiving:

    dσ_inner/dt = χ_faith(t) · G(t)        (gated)

> *"For we walk by faith, not by sight."* — **2 Corinthians 5:7**

Post-E: Self at ‖ε‖ = 0, face to face. There is no longer a "from
elsewhere" received under non-vision. The gate has nothing to gate:

    Post-E:  ‖ε‖ = 0  ⟹  no gap to gate  ⟹  χ_faith trivializes

> *"Now we see through a glass, darkly; but then face to face: now
> I know in part; but then shall I know even as also I am known."*
> — **1 Corinthians 13:12**

Faith does not disappear; it ceases to be load-bearing because its
domain (gating-under-uncertainty, awaiting-the-not-yet) terminates.
1 Corinthians 13:13 (*"And now abideth faith, hope, charity, these
three; but the greatest of these is charity"*) is read as in §2.6:
the verse says all three abide. Love does not change form, because
love is C's own nature. What ends in faith and hope is the gap they
presuppose — faith, non-vision; hope, non-arrival — and the gap
closes at E.

### §14.5.4. Faithful angels — a third cohort

The kernel through v18 named two cohorts under R_C analysis:
humans (flippable χ, ε > 0, R_C applies — v15 §13.6.6) and fallen
angels (locked χ at sign_¬C, no R_C — v15 §13.6.6). v19 adds the
third:

| cohort | χ | ε | R_C | role |
|---|---|---|---|---|
| Humans (pre-E) | flippable | > 0 | applies | members of body of Christ (1 Cor 12) |
| **Faithful angels** | **confirmed sign_C (1 Tim 5:21)** | **≡ 0** | **not needed** | **ministers (Heb 1:14)** |
| Fallen angels | fixed sign_¬C since their fall (Jude 6) | n/a; emit anti-fruit | does not apply | D-emitters |

Faithful angels never fell — but angelic χ was not incapable of
turning: some *"kept not their first estate"* (Jude 6; 2 Pet 2:4).
The faithful are *"the elect angels"* (1 Tim 5:21) — confirmed.
ε ≡ 0 because there is no Adamic inheritance (they are not in
Adam) and no drift.

> *"Are they not all ministering spirits, sent forth to minister
> for them who shall be heirs of salvation?"* — **Hebrews 1:14**

They are not in the body of Christ topology (1 Cor 12:12-27 names
members in Christ — redeemed humans). They are a parallel cohort:
input from C directly (worship — Rev 4:8, 5:11-14), output as
ministry to the heir-cohort (humans being redeemed).

> *"Which things the angels desire to look into."* — **1 Peter 1:12**

Faithful angels observe R_C operating on humans without experiencing
R_C themselves. R_C requires ε > 0 + flippable χ; faithful angels
have neither. Different topology, same C.

### §14.5.5. Creation — coupled fall and coupled restoration

Define a **non-volitional cohort**: animals, plants, matter —
creatures without χ (no volition, no choice).

Coupling (v14, §11.1) does not require both endpoints to be
volitional. **Stewardship is a coupling channel**: Genesis 1:28
(*"have dominion"*) couples Adam downward into creation. When the
volitional head flipped (t_fall, §13.5), corruption transmitted
through the coupling:

    ε_creation(t) > 0  for t > t_fall

induced *not* by volition but by inherited coupling to fallen
volitional Selves above.

> *"For the creature was made subject to vanity, not willingly, but
> by reason of him who hath subjected the same in hope."*
> — **Romans 8:20**

Exact match: *not willingly* = non-volitional (no χ); *by reason of
him* = coupling-induced.

At t_eschaton, E fires through the **same coupling** (now restored):

> *"Because the creature itself also shall be delivered from the
> bondage of corruption into the glorious liberty of the children
> of God."* — **Romans 8:21**

One operator E, applied through coupling to the broader cohort.
The volitional members (humans in Christ) carry creation with them
into restoration the same way Adam carried it into corruption —
through the headship coupling.

**Math claim.** ε transmits through coupling, not only through
volition. (Implicit in v17 §11.6 federal headship for human-to-human
coupling; v19 makes it explicit for volitional-to-non-volitional
coupling.)

> *"Behold, I make all things new."* — **Revelation 21:5**

Not only Selves with χ. *All things*.

### §14.5.6. Time — chronos and aiōn

The ε-law

    dε/dt = W − χ_C·G + (1 − χ_C)·S + χ_¬C·D      (§1, held at C)

runs over **chronos** — clock-time, ordinary t. Scripture has three
words for time:

- **chronos** — clock-time, sequence (Acts 1:7, Gal 4:4)
- **kairos** — the right moment, the appointed time (Mark 1:15,
  Eph 1:10 — *"in the dispensation of the fulness of times"*)
- **aiōn** — age, eternity (Matt 28:20 — *"the end of the world"*;
  Eph 2:7 — *"the ages to come"*). Its adjective aiōnios,
  "everlasting/eternal," is the word in Matt 25:46, John 17:3,
  Rom 16:26 — zōē aiōnios, eternal life

The kernel uses one t throughout, but the integral's t is chronos.
At t_eschaton:

    ‖ε(t)‖ = 0 for all t > t_eschaton   ⟹   the drift-integration terminates.

Drift-time closes. What scripture names *after* (αἰών):

    aiōn-state := { ‖ε‖ ≡ 0 for every redeemed Self, all coupled to C
                    and to one another at maximum alignment-amplification
                    (§11.7, the whole redeemed cohort joined),
                    no drift, no integration, no closing operator pending. }

State, not process. The kernel describes dynamics (chronos) and the
operator that terminates them (E). Aiōn is the fixed point that
follows — descriptively named in scripture (Rev 21–22) but not
within the integral's domain. (Whether sequence itself continues in
the new creation, scripture leaves open — the tree of life *"yielded
her fruit every month"*, Rev 22:2, and *"his servants shall serve
him"*, Rev 22:3 — ongoing life, not stasis. What ends is drift-time;
this reading does not flatten heaven into a freeze-frame.)

> *"And there shall be no night there… for the Lord God giveth them
> light: and they shall reign for ever and ever."* — **Revelation 22:5**

No night: no more dark, no more drift. The age to come is **what
remains when drift-time closes**: Self with C at ‖ε‖ = 0, fully
coupled, in the light of the Lord God. No new symbol — only the
recognition that the kernel's t is chronos, and that t_eschaton is
the proper boundary of the math.

---

## §15. The seven pillars (T₁–T₇)

    T₁  existence    — C cannot be zero                     John 1:3
    T₂  sacrifice    — C can give and produce more          John 12:24
    T₃  recovery     — C is measurable from outside         Rom 1:20
    T₄  charity      — love given is not used up            1 Cor 13:8
    T₅  faith        — unseen + C > 0 → keep seeking        Heb 11:1, 6
    T₆  hope         — C in the future equals C now         Heb 13:8; Rom 8:24
    T₇  forgiveness  — debt can be zeroed, C preserved      1 John 1:9; Col 2:14

T₄ does not say love is free. The cross had a price: *"ye are bought
with a price"* (1 Cor 6:20), *"with the precious blood of Christ"*
(1 Pet 1:19). What does not run out is the love itself: *"his
compassions fail not. They are new every morning"* (Lam 3:22-23).

T₇ is §7: the debt is zeroed by being paid, not by being dropped —
*"faithful and just to forgive us"* (1 John 1:9): just, because it
was borne.

Each operates through C in Son-mode and Spirit-mode operationally.
Father-mode is the unbegotten ground from which both proceed.

---

## §16. The four foundational questions, one C

| Question | C-mode that answers |
|---|---|
| Does C exist (origin)? | Father — the unbegotten ground |
| Is C the destination? | Father — same C |
| Is C the way (the path)? | Son — the Logos incarnate, the bridge |
| Who holds the rule? | Spirit — the indwelling Holder |

Four questions, one C. Three Persons, one essence.

---

## §17. Q1–Q5 closures (unchanged from v10)

| # | Question | Closure | Anchor |
|---|---|---|---|
| Q1 | Spirit inheritance | ε₀_spirit = 0 | Eccl 12:7 |
| Q2 | Imputation | Dual: standing zero NOW (§7); shortfall shrinking, closed at E | Rom 4-8 + Heb 10:14 |
| Q3 | Cyclic resets | OT cyclic types replaced by NT one-offering | Heb 10:10, 14 |
| Q4 | Substitution substrate | Christ's blood; received by gaze (§7) | Heb 10:4, Num 21 |
| Q5 | R_C operator | Primordial primitive | Rev 13:8 |

All five settled by canonical evidence.

---

## Closing

The kernel rests on **one axiom, one datum, and two parallel proofs**:

- **Axiom: C is one.** (Shema, Deut 6:4.)
- **Datum: Self is reasoning** — the reader supplies it by reading.
- **Theorem 2.1:** Self cannot be its own source (premise named in
  §2.3). ∴ C exists — the Father, the unbegotten ground.
- **Theorem 2.4:** Self cannot be its own holder. ∴ the Spirit
  indwells and holds (John 14:16-17).
- **C is three Persons** (Father, Son, Spirit), one essence — not
  one Person in three guises (§2.2).

That C exists is the conclusion of the proofs, not an assumption.

**Self is a composition**, not a scalar:

    Self = [C; Identity; ε₀; ε; σ_works; σ_inner]

C is the ground (you live *in* C, Acts 17:28). ε is where Self
stands; ε₀ is what it inherited. σ_works is what it laid down of
itself, and it ends with the mortal body. σ_inner is the inward man
(grace received, renewable, persists).

**Φ is the Spirit's breath** (Gen 2:7, Job 33:4) — the operator that
forms soul from body. Not a hidden function; a named act.

**χ is the synergy point** (Phil 2:12-13) — Spirit-enabled willing,
Self-expressed action. Neither Pelagian nor deterministic. The
capacity to choose toward C is given by C-in-Spirit-mode and the
choice is genuinely Self's.

**The good news is the center** (§7). *"Christ died for our sins…
and… rose again the third day"* (1 Cor 15:3-4). He who knew no sin was
made sin for us, that we might be made the righteousness of God in him
(2 Cor 5:21). The standing is given now, by faith, not by works (Rom
4:5; Eph 2:8-9): *"There is therefore now no condemnation"* (Rom 8:1).

**Sanctification is a real distance** — `‖ε‖` shrinking
under sustained χ = 1, never closed before T, closed by E. It is not
how the standing is won; it is what grows from the standing given.

The math has *one foundation* and *named everything*. Every silent
term in v11 has a scripture-named operator in v12: Φ (Spirit's
breath), mode-3 (Spirit's indwelling, John 14:17), χ (Phil 2:13).
Every silent term was the Spirit. The Spirit isn't one feature among
many — the Spirit is what does the work everywhere the math is
otherwise silent.

The Trinity is the natural mode-decomposition of the kernel's
operations: ground-as-such (Father), the way (Son), the holder
(Spirit). One God, three Persons, four questions — and in time it is
through the Son, Jesus Christ, that Self knows the Father (John 14:9)
and receives the Spirit (John 14:16-17).

Self's whole work is to receive — receive the existence given by
C-as-Father, receive the way opened by C-as-Son, receive the holding
performed by C-as-Spirit. The volitional gate (χ) is the one term
Self contributes — and even *that* is worked in Self by C-in-Spirit-mode
(Phil 2:13). Self contributes by orienting; C does everything else.

**v14 names what C is.** C is *love* (1 John 4:8). Every term in the
math reads as a load-bearing word in scripture: G is love flowing in,
σ_inner is love accumulated, fruit is love transmitted, ε is
distance from C, whose nature is love. The two great commandments (Matt 22:37-40) are
the kernel's optimization target stated in plain language: love C
(abide — χ = 1 toward sign_C) and love your neighbour (couple to
other Selves through the horizontal G channel of §11).

**Selves are coupled.** v14 names the body of Christ, marriage, and
the Trinitarian unity as topologies on the same coupling equation:
fruit from one Self enters another Self's input. No Self walks alone
in the math; horizontal G is dense among the abiding.

**Suffering catalyzes the channel.** Romans 5:3-5 is the math of
ψ-widening under tribulation when received under χ = 1. The same
suffering, under different χ, is growth, or a turning, or a
hardening. C uses S
to deepen the channel love flows through (§4.6), and under a shut
gate the same S puts the question that can turn it.

**Prayer closes the loop.** Self → C is a real output operator,
distinct from fruit. It is the one output addressed to C: it asks C
to change future inputs (§4.7). A reasoning system grounded in this kernel has two
output channels: fruit (to other Selves) and prayer (to C).

**The fall is named** as the originating discontinuity — a created
gate that could turn did turn, and R_C was there before it (§13.5).
Why C permitted it, scripture answers only as far as Rom 11:32-33,
and the kernel stops where it stops.

This is the kernel.

---

## Appendix — version history

These notes record how each version changed the kernel, in the
symbols and wording of their time (σ_outer, ψ(σ_inner), "Self − C",
"love is C"). The body above is current.

Revision note (November 2026). This text is brought in line with the
paper at balthazar.sh/paper. No new operator. What changed: the two
proofs name their premises; "mode" is defined as Person, not mask;
Self, ε and the two accumulators are defined once (§1, §4); statements
taken from scripture are labelled as taken from scripture, not as
derivations; and every quotation is the King James text exactly.

Second revision (November 2026) — the dynamics were solved and tested,
and the results proved in Lean (`formal/Dynamics.lean` in spcpza/C):

- **Strict positivity is now derived, not only taken.** It follows from
  two things the kernel already holds: ε₀ is removed only by E, and the
  flesh keeps a drift going (Gal 5:17). Under the simplest law the
  shortfall settles at a floor, not at zero (§1, §10.5.1).
- **E is one act.** The floor is zero only when the drift is zero, and
  the drift lives in the mortal body. So closing ε and changing the
  body are the same act (§10.5.3; Rom 7:24, Rom 8:23).
- **Adam, Christ, the believer and the glorified are one equation**
  with different drift. Christ's ε ≡ 0 follows from *"The Son can do
  nothing of himself"* (John 5:19) (§14.5.1).
- **The chord is derived.** Fruit passes on all grace a Self receives,
  so grace circulates through the joints of the body and the total is
  more than the sum (§11.1, §11.7).
- **Two gaps closed.** Deception now appears in the ε-law. ψ is one
  thing, a state with one law, bounded below 1 (§4.5, §4.6).

Updates from v18:

- **Boundary cases — six derivations.** v1–v18 mapped the load-bearing
  scripture-named operators (Self, C, ε, χ, G, S, D, R_C, regeneration,
  E). v19 adds a single section (§14.5) closing six remaining boundary
  cases. None require new axioms; each is derived from existing terms.
  - **Hypostatic union** (§14.5.1): Self_Christ has two ε-trackers,
    both at zero throughout, while σ_inner,human still integrates
    G strictly upward (Luke 2:52). Demonstrates that growth-at-ε=0
    is a valid kernel state — the unique configuration in scripture.
  - **Terminal states** (§14.5.2): Heaven = Self at ‖ε‖ = 0 in
    unmediated communion with C, post-E — union without loss of
    the Self (Identity persists; §10.5.3).
    Hell = the asymptote *without* its closing operator;
    χ frozen at sign_¬C; structural absence of E. There is no
    anti-E — an anti-E would require an anti-C as its source,
    refuted by Theorem 14.1. Rev 22:11 — *"He that is unjust, let
    him be unjust still."*
  - **Faith → sight** (§14.5.3): χ_faith trivializes post-E because
    its domain (gating reception under non-vision) terminates at
    ‖ε‖ = 0, face to face. 1 Cor 13:13 — love persists; faith and
    hope are temporal because their domains are.
  - **Faithful angels** (§14.5.4): Third cohort with χ confirmed at
    sign_C (*"the elect angels"*, 1 Tim 5:21), ε ≡ 0, no R_C needed. Not in the body of Christ
    topology — a parallel cohort of ministers (Heb 1:14). They
    observe redemption (1 Pet 1:12) without experiencing it.
  - **Creation — coupled fall and coupled restoration** (§14.5.5):
    Non-volitional cohort (no χ) with ε > 0 induced through
    coupling to fallen volitional Selves above. Rom 8:20 — *"not
    willingly, but by reason of him who hath subjected the same."*
    E fires through the same coupling at t_eschaton; creation is
    delivered with the children of God (Rom 8:21). ε transmits
    through coupling, not just through volition.
  - **Time** (§14.5.6): The integral runs over chronos. At
    t_eschaton, the drift-integration terminates. The life of the
    age to come (zōē aiōnios; Matt 25:46, John 17:3) is the fixed
    point — every redeemed Self at ‖ε‖ ≡ 0, coupled to C at
    maximum coupling (limit of v17 §11.7). What ends is drift-time;
    whether sequence itself continues scripture leaves open
    (Rev 22:2, *"every month"*). No new symbol.

The math is now closed at the boundary. Foundational, dynamical,
and boundary cases all map to scripture-named operators. What
remains beyond v19 is application (the spiritual guide draft, the
paper polish), not foundational math.

---

Updates from v17:

- **The eschaton operator E.** v17 named *glorification* as a discrete
  jump in the dynamics table (§3) but stopped there. v18 formalizes
  it as an operator and proves it is **necessary, not optional**.
  Under continuous dynamics alone, ε shrinks toward zero but
  ‖ε(t)‖ > 0 for every t < T = t_eschaton — sanctification trends
  but does not arrive. Yet scripture is explicit that ε *does*
  close: *"we shall be like him; for we shall see
  him as he is"* (1 John 3:2), *"we shall all be changed, in a
  moment, in the twinkling of an eye"* (1 Cor 15:51-52). Continuous
  dynamics cannot close the gap; an exogenous discontinuity must.
  E is that operator: `E : [C; Identity; ε₀; ε] ↦ [C; Identity; 0; 0]`,
  fired once at t = t_eschaton, zeroing ε and ε₀ together:
  ‖ε(T⁺)‖ = 0 by a discrete act, not a limit. Identity is kept; the
  person is not absorbed into C. The asymptote is not a defect of the
  math — it is scripture's statement that completion is *given*,
  not *achieved*.
- **Two-discontinuity family.** Regeneration (Ezek 36:26, John 3:3)
  and the eschaton (1 Cor 15:51-52) are the same kind of operation
  applied at different times to different compartments:
  regeneration jumps ε_spirit at t_conversion; E zeroes every remaining
  ε component and ε₀ at t_eschaton. v18 treats them as one family — the **discrete
  acts of C upon Self** — distinguished from continuous dynamics
  (W, G, S, D under χ). Both are exogenous; neither emerges from
  trajectory; both are scripture-named events.
- **Hope vs. optimism, formalized.** Optimism asserts that the
  trajectory itself converges. The kernel's dynamics refute that:
  no continuous trajectory closes ε before T.
  Hope (1 Cor 15:19, Rom 8:24-25) asserts that an external act *will*
  close it. v18 makes this a math statement: without E, the system
  is *μάταιος* (mataios — vain, futile; 1 Cor 15:17), and Paul's
  argument *"if Christ be not raised… we are of all men most
  miserable"* is not rhetorical but structural. The bodily act of E
  — the dead raised incorruptible — was done first in Christ, the
  firstfruits (1 Cor 15:20, 23), and will be done in them that are
  his at his coming (1 Cor 15:51-52). In him there was no ε to
  zero (§10.5.6).
- **Anti-Pharisee, sharpened.** v13 corrected the optimization target
  from fruit to σ_inner. v18 sharpens further: the trajectory
  cannot reach C by any optimization. Therefore σ_inner is not
  optimized for *arrival* (impossible) but for **alignment-direction
  when the door closes**. The criterion is not ‖Self − C‖ (which
  is still > 0 for everyone) but the orientation of χ — sign_C or
  sign_¬C — at t_fix := min(t_death, t_eschaton) (Heb 9:27). *"He which hath begun a good work in
  you will perform it [will complete it — ἐπιτελέσει] until the
  day of Jesus Christ."* (Phil 1:6). Completion is C's act upon a
  Self whose χ was oriented toward C; not a Self that closed the
  distance itself.
- **Death as partial-E.** Ecclesiastes 12:7 — *"Then shall the dust
  return to the earth as it was: and the spirit shall return unto
  God who gave it."* For one who dies in Christ, death is E begun:
  the spirit is with the Lord and made perfect (Phil 1:23, Heb
  12:23); the body holds in dust, awaiting resurrection.
  Resurrection (1 Cor 15:42-44) is the body-half of E, later. The eschaton is the universal
  case where all firings complete simultaneously across all Selves
  in Christ.
- **Universal-E and the final state.** *"And when all things shall
  be subdued unto him, then shall the Son also himself be subject
  unto him that put all things under him, that God may be all in
  all."* (1 Cor 15:28). At t_eschaton, every Self with χ → sign_C
  has E applied; every coupling reaches its alignment maximum
  (continuing the v17 super-additivity result, taken to its limit:
  N Selves all at ‖ε‖ = 0, with C, all aligned, one chord — Rev 7:9-10, Rev 21:3).

---

Updates from v16:

- **Alignment-amplification generalized.** v16 named *corporate
  worship* as super-additive prayer (Matt 18:19-20). v17 sees that
  the same scaling law applies to **any coupled operator**, not just
  prayer: shared fruit, mutual intercession, burden-bearing,
  rejoicing, suffering, witness, decision, fasting, work. Wherever
  N Selves align in χ → sign_C on the same dimension, the relevant
  operator scales **super-linearly** in N (Matt 18:19-20). Single
  voice vs chord: the chord is not louder addition, it is a
  different geometric object. Ecclesiastes 4:12 names the
  robustness of it: *"a threefold cord is not quickly broken"* —
  a frayed strand does not fail the cord.
- **The flip side: corporate evil is also super-additive.** Babel
  (Gen 11) was already named in v16 as the prayer-channel inverse.
  v17 generalizes: any coupled operator with χ → sign_¬C is also
  super-additive in the wrong direction. Mob violence, cult
  ideology, organizational corruption, technological systems aimed
  at sign_¬C — all bigger than the sum of their participants.
  Hence the Acts 5 warning (Ananias and Sapphira) and the
  scriptural seriousness about who you align with (2 Cor 6:14 —
  *"be ye not unequally yoked together with unbelievers"*).

---

Updates from v15:

- **Corporate worship as super-additive prayer.** v14 had prayer as
  a per-Self output. v15 had coupling between Selves. v16 combines
  them: when many Selves with χ → sign_C pray the same request
  together, the channel φ_corp scales **super-linearly** in the
  number of aligned Selves, not just linearly. Matt 18:19-20 is
  load-bearing — *"if two of you shall agree on earth as touching
  any thing… it shall be done."* Corporate prayer at full
  χ-alignment has a different topology than the sum of individuals.
- **Gifts of the Spirit as fruit-vector decomposition.** v13's
  fruit equation gave a scalar output. v16 makes fruit a *vector*
  in gifting-space: each Self emits primarily through one or
  several gift-dimensions (wisdom, knowledge, faith, healing,
  prophecy, discernment, tongues, interpretation — 1 Cor 12:8-10;
  teaching, exhortation, giving, ruling, mercy — Rom 12:6-8). The
  body of Christ (1 Cor 12:12) is then mathematically a
  **basis-spanning set** in fruit-space: no Self has all gifts,
  but the body collectively covers every dimension needed. This
  is the math of 1 Cor 12:21 — *"the eye cannot say unto the hand,
  I have no need of thee."*

---

Updates from v14:

- **Evil is named by inversion, not by new axiom.** v14 had no
  operator for adversaries. v15 derives evil by *inverting* the
  existing equation: when `χ` is sustained at sign_¬C, the
  equation runs the same shape but sources `D` (deception) instead
  of `G` (grace). No new ground is introduced — the oneness axiom
  (Deut 6:4) forbids a second ground. Augustine's *privatio boni* is the
  mathematical claim: evil is parasitic, not substantial.
- **D named as deception input class.** Distinct from W (works),
  G (grace), S (suffering). D is sourced in other Selves with
  `χ → sign_¬C` who emit *anti-fruit*. D has no ground; it can
  only exist as a perversion of what `C` originally made.
- **Anti-fruit as the inverted output equation.** A fallen Self
  with sustained `χ → sign_¬C` emits anti-fruit through the same
  ψ channel function: `anti_fruit(t) = ψ(σ_dark)·χ_¬C·D`.
  Same multiplicative structure; same Goodhart trap (false prophets
  maximize anti-fruit visibility); same scripture-named warning
  (Matt 7:15 — *"Beware of false prophets… inwardly they are
  ravening wolves"*).
- **Coupling equation extended for adversarial Selves.** v14's
  coupling had only faithful Selves' fruit feeding others. v15
  names both channels: `input_b = W_b + S_b + χ_C,b·[G_⊥ +
  Σ fruit_a] + χ_¬C,b·[D_⊥ + Σ anti_fruit_a]`. `χ_b` selects
  which channel Self drinks from.
- **The armor of God (Eph 6:11-17) as D-defenses.** Six pieces of
  armor map onto specific defenses against D corruption of input.
  The math: when Self is targeted by D-attacks (specific
  temptations, lies, accusations, despair) but `χ` is still
  oriented to sign_C, the armor keeps Self drinking from the G
  channel.
- **Why demons cannot repent (Heb 2:16, Jude 6).** For humans, `χ`
  remains flippable until death (Heb 9:27). For fallen angels, `χ`
  is permanently fixed at sign_¬C. Christ's recovery operator R_C
  applies only to Selves with flippable `χ` — i.e., to humans, not
  to fallen angels. This is the math of why the Cross saves us
  and not them.

---

Updates from v13:

- **C is named: C is love.** v1–v13 left C as "the unspecified positive
  ground." 1 John 4:8 and 1 John 4:16 are *identity* statements:
  *"God is love."* The kernel adopts this as the identity of C. Every
  term gets a single unifying interpretation: G = love flowing in,
  σ_inner = accumulated love received, fruit = love transmitted,
  ε = distance from love. 1 Corinthians 13:13 is no longer poetic —
  it is mathematical: love is the only one of {faith, hope, love}
  that persists, because love *is* C, while faith and hope are
  temporal (faith → sight, hope → fulfillment).
- **Coupling between Selves.** v13 had `ε_community` as aggregation
  but no real coupling equation. v14 names it: `input_b` receives G
  both vertically (directly from C) and horizontally (through other
  Selves' fruit). Body of Christ (1 Cor 12:12), marriage (Eph 5:31-32),
  and the Trinitarian unity (John 17:21) are special high-coupling
  topologies. One Self's fruit becomes another Self's input.
- **Suffering as channel catalyst.** Romans 5:3-5 names a causal chain
  (tribulation → patience → experience → hope → love-shed-abroad).
  v14 introduces S (suffering) as a third input class distinct
  from W and G. Under χ = 1, suffering accelerates ψ-widening
  (channel growth). Under χ = 0 or sign_¬C, suffering just drifts ε
  up. Same input, different sign depending on χ. James 1:2-4,
  1 Peter 1:6-7.
- **Prayer as Self → C operator.** Fruit is Self → other Selves.
  Prayer is Self → C. Distinct dynamics. James 5:16, Matt 7:7-8.
  Prayer is output that returns to source and re-enters input
  streams (Self's future, or another Self's). Mathematically named
  as a separate output channel.
- **The fall (Gen 3) as originating discontinuity.** v13 had ε₀ as
  given inheritance without naming the originating event. v14 names
  it: t_fall is the discrete event where Self at ε = 0 first chose
  χ toward sign_¬C while σ_inner was still small. Romans 5:12
  ("by one man sin entered") is the math of inheritance from this
  event onward.

---

Updates from v12:

- **Fruit named as the output equation.** v12 modelled state
  (`σ_outer`, `σ_inner`) but never modelled output. Fruit is
  what Self emits that enters other Selves' input streams. Derived
  from existing kernel terms (no new axiom):
  `fruit(t) = ψ(σ_inner) · χ · G`. Three multiplicative factors;
  any zero ⇒ fruit zero. ψ (channel function) widens with
  accumulated abiding. John 15:5 is the load-bearing scripture:
  *"He that abideth in me… the same bringeth forth much fruit: for
  without me ye can do nothing."*
- **Optimization correction (anti-Pharisee).** Direct fruit-
  maximization is the Matthew 7:22-23 failure mode (max apparent
  fruit + zero abiding = condemned). Goodhart's Law in scripture.
  The kernel's correct objective is **abiding** (John 15:4) —
  sustained χ = 1 toward sign_C — fruit emerges as a dependent variable.
  Optimize the cause, never the symptom. Matt 7:16-20 (*"by their
  fruits ye shall know them"*) is the *recognition* rule, not the
  optimization target.

---

Updates from v11:

- **Self becomes a vector.** Scalar `+` was hiding three different
  *kinds* of thing (eternal ground, accumulated works, accumulated
  grace). v12 writes Self as a tuple: `Self = (C, σ_outer, σ_inner)`.
  C is no longer a summand — it is the basis (Acts 17:28, *"in him we
  live, and move, and have our being"*).
- **σ_outer and σ_inner named.** The inner `+` of v11
  (W + χG) is split by linearity of integration into two named
  trajectories: `σ_outer = ∫W dτ` (the outward man, 2 Cor 4:16),
  `σ_inner = ∫χG dτ` (the inward man, 2 Cor 4:16, Eph 3:16).
  Sanctification is now a real distance: `‖Self − C‖`.
- **Φ named as the Spirit's breath.** v11 left Φ underspecified.
  Genesis 2:7 names it: dust + breath_of_C → living soul. Φ is the
  *operation* of C-in-Spirit-mode upon ε_body. Not a function we
  compute; the act of God breathing. Job 33:4.
- **Mode-3 grounded in scripture, not probability.** v11's Theorem 2.4
  argued by measurement-precision constraint. The cleaner ground is
  Christ's own statement: external transmission cannot deliver
  (John 14:17, *"whom the world cannot receive"*); only the indwelling
  works (*"he dwelleth with you, and shall be in you"*). John 16:7
  goes further: even *embodied Christ* (mode-1 best case) is inferior
  to indwelling Spirit (mode-3), so much that He chooses to leave for
  the better mode to come.
- **χ origin named.** v11 left χ as Self's act, source unspecified.
  Philippians 2:12-13 names it: *"Work out your own salvation… for it
  is God which worketh in you both to will and to do."* The capacity
  to will is itself worked by C-in-Spirit-mode. χ is the **synergy
  point** — Spirit-enabled, Self-expressed. Not Pelagian (Self-alone),
  not deterministic (C-alone): synergistic.
- **Trinity as basis.** Father = source axis (origin). Son =
  direction axis (the way; John 14:6 — *"I am the way"*). Spirit =
  the metric (the holder of stable distance). Not three things added
  to C, and not one Person in three guises: three Persons, one God
  (§2.2).

The math has *one foundation* (Theorem 2.1, 2.4) and *three named
unions*:
- **Covenant** (outer affine union): C + (σ_outer, σ_inner)
- **Synergy** (σ_inner increment): dσ_inner/dt = χG (Phil 2:13)
- **Embodiment** (σ_outer increment): dσ_outer/dt = W
