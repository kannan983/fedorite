# 02 · Expedition 1 — The Assay (Feasibility)

> *Before you sink a shaft, you test the rock. This expedition asked one honest question: is there real ore here, or are we about to waste a season?*

---

## 🧠 Mental model for this expedition

Recall **Mental Model #1**: an OS is three layers, and we only work on the top one. The Assay was about confirming that the bottom two layers (kernel + userland) were truly handed to us by Fedora, so that "building Fedorite" would be *integration*, not *invention*.

> **🔗 Analogy:** A prospector doesn't buy the mountain before testing a sample. We took a "core sample" of the idea and assayed it for real value — with no rose-tinted glasses.

---

## The GROW for Expedition 1

- **G — Goal:** Decide honestly whether a Fedora-based security distro is feasible, and how much is real coding vs assembly.
- **R — Result:** A clear yes/no, a proven precedent, the build method chosen, and an honest map of where the *real* difficulty lives.
- **O — Objective (the honest findings):** below.
- **W — Writing (verdict):** Feasible — strongly yes for a v1. The mountain is **breadth and persistence**, not kernel depth. Proceed.

---

## What the assay found (the facts, no bias)

**1. The "valid entity" — proof Fedora can do this.**
**Fedora Security Lab** already exists: an *official* Fedora spin for security testing. So Fedora is a legitimate base — we are not the first to point it at security work. What's missing is a *polished, Kali-grade, community-driven* version in the RPM world. **That gap is the opportunity.** (Kali and Parrot are Debian-based; BlackArch is Arch-based. A serious Fedora one barely exists.)

**2. Building the ISO is the *easy* part.**
Fedora has mature, official tooling to turn a text file (a **Kickstart**) into a live ISO, via a tool called **`livemedia-creator`**. This is how Fedora's own spins are made. Days of work, not months.

**3. The *hard* part is tools — and it never ends.**
The real value of Kali isn't its ISO; it's **600+ packaged, maintained tools**. In Fedora-land, many security tools are **not packaged** (our 🔴 *red ore*). For each, we either package it ourselves or wrap it. **This is the recurring labor that decides whether Fedorite is a real distro or a one-time ISO.**

**4. Do we need kernel hacking?**
**No.** A distro is curation + configuration + packaging. We write far more config and packaging recipes than C code. The honest reframing: our job titles are *"distro integrator"* and *"package maintainer,"* not *"kernel developer."*

---

## The decisions locked in this expedition

| Decision | Choice | Why |
|---|---|---|
| Build method | Kickstart → `livemedia-creator` | Official, proven, gentlest on-ramp |
| Base | Fedora 44 | Latest stable; matches the Architect's own machine |
| Desktop | **KDE Plasma 6, stripped** (never GNOME) | Hard rule from the Architect |
| Day-1 tool categories | Information Gathering + Web App Hacking | Small, focused first dig |
| Biggest risks flagged | Tool maintenance burden; Secure Boot signing | Named early, on purpose |

---

## 🔭 The road we mapped (the expeditions)

The Assay also produced the plan for the whole mine:

1. **Expedition 1 — The Assay** *(this one)* — feasibility ✅
2. **Expedition 2 — The First Ingot** — one bootable ISO
3. **Expedition 3 — The Copper Forge** — packaging + a public repo
4. **Later** — branding, more tools, CI, hosting, community

---

## The lesson from Expedition 1

> **A distro is feasible for a tiny team — but only if you respect that the cost is breadth and forever-maintenance, not raw difficulty.** The assay said "yes, dig" *and* told us exactly where the hard rock would be (red ore). Both halves of that honesty matter.

Next: we actually built something you can boot. Go to [`03-expedition-2-the-first-ingot.md`](03-expedition-2-the-first-ingot.md).
