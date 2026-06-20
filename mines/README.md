# ⛏️ The Fedorite Mine

> *Every operating system is a mountain. Most people live on the surface. A few learn to dig.*

Welcome to **the Mine** — the home of **Fedorite**, an open-source, Fedora-based security-testing operating system, and the complete record of how it is being built, from the first swing of the pickaxe.

---

## 🪨 What is Fedorite?

**Fedorite** is a Linux distribution built on **Fedora**, aimed at security testing and ethical hacking — think *Kali* or *Parrot OS*, but from the Fedora (RPM) world, where no serious equivalent yet exists. It ships as a single downloadable **live ISO** that is:

- a **clean daily-driver desktop** (KDE Plasma 6, stripped down), and
- a **loaded hacking workstation**, with security tools organized into categories,

…the same system, one download.

### Why "Fedorite"? (the theme)

A **fedorite** is our name for a rare, precious mineral hidden deep in rock. You don't find it lying on the ground — you **dig, dust, and assay** for it. That is exactly what security testing *is*: a vulnerability is a rare seam of value buried inside a system, and finding one is striking ore.

So the whole project wears a **mining theme**, and we mean it literally, because the analogy is *true*:

| In the mine… | …in the project |
|---|---|
| You dig for rare fedorite ore | You hunt for rare bugs/vulnerabilities |
| You need good, well-kept tools | You need a maintained security toolset |
| Raw ore is smelted into usable ingots | Source code is built into installable packages |
| Ingots are shipped on rail to every camp | Packages ship via `dnf` to every machine |
| A handbook teaches new miners the craft | This documentation teaches new contributors |

Keep this analogy in your head. Every concept in this project maps onto it, and we use it on purpose so that hard ideas feel concrete.

---

## 🗺️ Map of the Mine (how this folder is organized)

```
mines/
├── README.md            ← you are here (the mine entrance)
├── GLOSSARY.md          ← the miner's dictionary (theme word → real tech term)
│
├── minershandbook/      ← THE LEARNING HANDBOOK (read this in order)
│   ├── 00-start-here-mental-models.md   ← read this FIRST
│   ├── 01-the-grow-framework.md         ← how we make decisions
│   ├── 02-expedition-1-the-assay.md     ← Phase 1: is there ore here? (feasibility)
│   ├── 03-expedition-2-the-first-ingot.md ← Phase 2: building the first ISO
│   └── 04-expedition-3-the-copper-forge.md ← Phase 3: packaging + the public repo
│
├── ledger/
│   └── what-you-gave-what-i-built.md    ← Architect vs Builder: who did what
│
├── museum/             ← THE PUBLIC FACE (blog, brand, screenshots, site plan)
│   ├── fedorite-the-mineral.md  ← real mineralogy + our origin lore
│   ├── brand-and-palette.md     ← color palette (from the real mineral), logo, fonts
│   ├── how-to-build-the-site.md ← plan for the website + blog
│   ├── blog/                    ← blog post drafts
│   └── screenshots/             ← image vault (milestone captures)
│
├── ARCHITECTURE.md      ← how the whole system is wired together
└── CONTRIBUTING.md      ← how a new miner joins the dig
```

> **The colors are real.** Fedorite's palette (rose `#E06B8B`, pearl `#F1EBE9`, dark shaft `#14161C`) is mined from the actual mineral's colors — *Colorless, Light red, Pearl white*. See [`museum/brand-and-palette.md`](museum/brand-and-palette.md).

**If you are brand new:** read `minershandbook/00-start-here-mental-models.md`, then go in number order. The handbook is written for a complete beginner and climbs gently to expert.

---

## 👥 Who built this?

Fedorite is built by two roles working together:

- **The Architect** (Kannan) — owns the vision, the direction, and every real decision. Decides *what* we mine and *why*.
- **The Builder** (Claude) — does the digging: research, implementation, packaging, testing. Decides *how*, and reports back honestly.

The full split of "what was given" vs "what was built" lives in [`ledger/what-you-gave-what-i-built.md`](ledger/what-you-gave-what-i-built.md). We keep that ledger honest on purpose — it's how a solo vision becomes a real, contributable project.

---

## 🚦 Current status

| Expedition (Phase) | What it is | Status |
|---|---|---|
| 1 — The Assay | Feasibility & research | ✅ Done |
| 2 — The First Ingot | First bootable ISO | ✅ Done & boot-tested |
| 3 — The Copper Forge | Packaging + public repo (COPR) | ✅ Live & public |
| 4 — Wiring the Depot | ISO built from our own repo; forged `dalfox` | ✅ Done & verified |
| 5 — Polish & Persistence | boot/login/UI fixes, `fedorite-kde-theme`, Anaconda installer, auto-screenshot harness | ✅ Done & verified |
| Docs — The Handbook | This documentation | 🚧 Growing each expedition |
| Next | (1) persistent dev VM + theme v2 · (2) full tool arsenal · (3) signing + site + release | ⏳ Upcoming |

> **Fedorite is now daily-driver-ready:** auto-boots → autologins → rose-branded KDE → full signed tool belt → "Install to Hard Drive." See [`RESUME.md`](../RESUME.md) for the exact pickup point.

**Try it (on any Fedora machine):**
```bash
sudo dnf copr enable kannan-08/fedorite-tools
sudo dnf install fedorite-tools-web
```

---

*This handbook grows expedition by expedition. Nothing here is final; everything here is true as of the last update.*
