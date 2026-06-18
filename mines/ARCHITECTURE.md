# 🏗️ Fedorite Architecture

> *How the whole mine fits together — the forges, the depots, the rails, and the expedition kit — on one page.*

This document is the bird's-eye view. If the handbook chapters are "how we dug each level," this is "the map of the entire mine." Read [`minershandbook/00-start-here-mental-models.md`](minershandbook/00-start-here-mental-models.md) first if the terms are new.

---

## 🧠 Mental model: a factory town, not a single machine

Fedorite is not one program. It's a small **factory town** with four districts that hand work to each other:

```
        ┌──────────────────────────────────────────────────────────────┐
        │                    THE FEDORITE FACTORY TOWN                   │
        │                                                                │
        │   ① SOURCES        ② THE FORGE        ③ THE DEPOT      ④ RAILS │
        │   (recipes)   ──►  (COPR builds)  ──► (the repo)   ──► (dnf)   │
        │   .spec files      .rpm ingots       public, signed   to users │
        │                                                                │
        │        └────────────► ⑤ THE EXPEDITION KIT (the ISO) ◄─────────┘
        │                         bakes in the rails + a starter kit      │
        └──────────────────────────────────────────────────────────────┘
```

> **🔗 Analogy:** ① is the recipe book, ② is the smelter, ③ is the warehouse, ④ is the delivery rail, and ⑤ is a pre-packed expedition crate that already contains a map to the warehouse. A customer can either get crates delivered by rail (`dnf`) or buy the whole pre-packed expedition (the ISO).

---

## The five components in detail

### ① Sources — the recipes (`.spec` files)
Plain-text build instructions, one per tool, version-controlled in `packaging/`. Each recipe turns one piece of source (🔴 red ore) into one installable ingot. *This is the only place a human edits to add or update a tool.*

### ② The Forge — COPR
Fedora's free build service. Takes a recipe + source, builds it in a **clean room** (a fresh chroot, so builds are reproducible), and **GPG-signs** the result. Project: `kannan-08/fedorite-tools`.

### ③ The Depot — the package repository
The public, signed shelf where finished ingots live:
`https://download.copr.fedorainfracloud.org/results/kannan-08/fedorite-tools/`
Anyone on Fedora can point `dnf` at it.

### ④ The Rails — `dnf`
Fedora's package manager. Once a machine knows about our depot (via the **claim ticket**, `fedorite-release`), `dnf install` and `dnf upgrade` move ingots from depot to machine — install, update, remove, verify-signature, all standard.

### ⑤ The Expedition Kit — the ISO
A bootable live image (built by `livemedia-creator` from `fedorite-live.ks`). It is a *consumer* of the other four: the plan is to **bake `fedorite-release` + a starter tool-belt into the ISO**, so a freshly-installed Fedorite already knows the depot and can `dnf upgrade` to stay fresh.

---

## Package taxonomy (what kinds of ingots exist)

```
fedorite-release            ← the claim ticket (ships the .repo file)
│
fedorite-tools              ← "everything" tool-belt   (meta, planned)
├── fedorite-tools-web      ← web-hacking tool-belt     (meta, built)
│     Requires: sqlmap, ffuf, gobuster, nuclei, whatweb
├── fedorite-tools-recon    ← recon tool-belt           (meta, planned)
└── …more categories…
│
sqlmap, dalfox, …           ← individual tool ingots (the red ore we smelt)
nmap, ffuf, nuclei, …       ← green ore: pulled straight from Fedora, we don't ship these
```

**Rule:** we only *package* red ore. Green ore is referenced by name in the tool-belts and comes from Fedora's own depot. We never re-ship what Fedora already ships.

---

## Two ways a miner gets Fedorite

```
PATH A — "I run Fedora, just give me the tools"
   dnf copr enable kannan-08/fedorite-tools   (or install fedorite-release)
   dnf install fedorite-tools-web
   → tools arrive by rail; dnf upgrade keeps them fresh

PATH B — "Give me the whole system"
   download Fedorite-Live-KDE-44.iso → boot/install
   → arrives with KDE + starter tools + the depot pre-wired
   → dnf upgrade keeps OS and tools fresh, together
```

Both paths converge on the same depot and the same `dnf upgrade` story. That's the design's elegance: **one supply chain feeds both the ISO and the upgrade path.**

---

## The update flow (how "fresh" reaches everyone)

```
maintainer edits a recipe / bumps a meta
        │
   copr-cli build  →  COPR forges + signs  →  depot updated
        │
        ├─► existing machines:  `dnf upgrade`  pulls the new ingots
        └─► new downloaders:    next ISO build bakes them in
```

---

## Build & host environment

| Thing | Where | Notes |
|---|---|---|
| Recipes & blueprint | `packaging/` in this repo | `.spec` files + `fedorite-live.ks` |
| Build/forge (tools) | COPR (`kannan-08/fedorite-tools`) | clean-room, signed |
| Build (ISO) | a disposable Fedora 44 VM | `livemedia-creator --no-virt` |
| Hosting (tools) | COPR (Fedora infra) | free; may graduate to self-hosted `repo.fedorite.org` later |
| Hosting (ISO + project) | Architect's website (planned) | downloads + blog + docs |

---

## Known architectural decisions & their trade-offs (honest)

| Decision | Why | Trade-off we accept |
|---|---|---|
| COPR (not self-hosted) to start | free build+host+signing, fast | URL is `kannan-08/...` not branded yet |
| Native RPMs (not pipx/go wrappers) | clean, `dnf`-owned, reproducible | more recipe work per tool, up front |
| Self-contained Kickstart | `spin-kickstarts` retired in F44 | we maintain the whole blueprint ourselves |
| Live ISO is read-only | standard for live media | tool updates only persist on *installed* systems |
| Secure Boot | flagged as the hardest future problem | may require key enrollment or signing work later |

---

## What's next on the map

1. **Wire the depot into the ISO** (`fedorite-release` + `fedorite-tools-web` in `%packages`) — close the loop.
2. **Forge more ingots** — package the rest of the red-ore tools (recon + web), starting with a Go tool to learn the compiled-binary recipe.
3. **Branding** — a `fedorite` COPR group (so the URL is `fedorite/tools`), and eventually a self-hosted, branded depot.
4. **The 3-month test** — Architect runs Fedorite on a VM, hardens it toward daily-driver stability.

*This architecture updates as the mine deepens.*
