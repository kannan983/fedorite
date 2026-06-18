# 01 · The GROW Framework — How We Decide

> *A mine without a plan is just a hole. GROW is how every Fedorite decision gets made, written down, and defended later.*

Before any work, we run the idea through **GROW**. It forces honesty (no hype), keeps us efficient (no wasted digging), and leaves a record anyone can audit. Four letters:

```
G — Goal       Where are we trying to get to?
R — Result     What does "done" actually look like, concretely?
O — Objective  What are the honest, no-bias findings? (the facts on the ground)
W — Writing     The plain verdict — what we'll actually do, said simply.
```

---

## 🧠 Mental model: GROW is the assay report before you dig

Real miners don't sink a shaft on a hunch. They take a sample, **assay** it (test it), and write a report: *what we hoped to find, what the rock actually contains, and the honest call on whether to dig.* GROW is that report, applied to every feature and phase.

> **🔗 Analogy:** GROW is the difference between *"let's dig here, feels lucky"* and a geologist's signed report. One wastes a season; the other earns trust and money.

---

## The four parts, in detail

### G — Goal
The destination, in one or two sentences. Not the steps — the *summit*.
*Example (Phase 1):* "Decide, honestly, whether a Fedora-based security distro is feasible and worth building."

### R — Result
What the finished thing looks like, concretely enough that you'd know it when you see it. This is the **definition of done**.
*Example (Phase 2):* "A 2.8 GB live ISO that boots to a KDE desktop with our tools installed."

### O — Objective
The **unbiased findings**. This is the most important letter. Here we write what is *actually true* — including bad news — with no spin. Research goes here. Reality checks go here. The things we'd rather not admit go here.
*Example:* "3 of the tools we planned (`naabu`, `assetfinder`, `wfuzz`) are NOT in Fedora's repos. We found this by testing on a real machine before building."

### W — Writing
The plain-English verdict and the decision. Short. No jargon for its own sake. A human reading only this paragraph should understand what we're doing and why.
*Example:* "Feasible: strongly yes for a v1; the hard part is tool maintenance, not building images. We proceed."

---

## Two rules that keep GROW honest

1. **No bias in the Objective.** If the rock is poor, the report says the rock is poor. We would rather kill a bad idea cheaply than discover it expensively. Throughout this project, the Builder is required to give the *real* reality — "does it even need coding? what's the catch?" — not the flattering one.

2. **Teach while you decide.** Every GROW pass is paired with a **mental model** and an **analogy**, so the Architect (and future readers) don't just get the answer — they get the *understanding*. That's why this handbook exists at all.

---

## Why we work in expeditions (phases)

We never try to build the whole mountain at once. We run **expeditions** — bounded phases, each with its own GROW, each ending in something real you can hold:

| Expedition | Goal (short) | The "ingot" it produced |
|---|---|---|
| 1 — The Assay | Is this feasible? | An honest yes + a plan |
| 2 — The First Ingot | Build one bootable ISO | `Fedorite-Live-KDE-44.iso` |
| 3 — The Copper Forge | A real supply chain | A public, signed package repo |

Each expedition's chapter in this handbook is structured the same way: **mental model → the GROW → what we actually did, step by step → the lessons.**

> **🔗 Analogy:** You don't dig a mile-deep mine in one go. You dig **levels** — secure one, timber it, *then* go deeper. Each level is usable on its own and makes the next one safe.

---

## The cadence you'll see everywhere

Every chapter and every work session follows the same rhythm, on purpose:

```
1. Mental model   — the "way of seeing" for this piece
2. Analogy        — make the abstract concrete
3. GROW           — Goal, Result, honest Objective, plain Writing
4. Do the work    — real commands, real output
5. The lesson     — what we now know that we didn't before
```

Hold this rhythm in mind as you read the expeditions next. Start with [`02-expedition-1-the-assay.md`](02-expedition-1-the-assay.md).
