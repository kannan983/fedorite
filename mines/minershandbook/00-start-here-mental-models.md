# 00 · Start Here — The Mental Models

> *Read this chapter before any other. It gives you the four "ways of seeing" that make everything else in the mine obvious. If a later chapter ever confuses you, the fix is almost always to come back here.*

This handbook is for a complete beginner. If you have never built an operating system, never written a package, never touched Fedora — **you are exactly who this is for.** We climb slowly. We never assume.

---

## 🧠 Mental Model #1 — An OS is a mountain with three layers

People think building an operating system means writing one from nothing. It almost never does. A real OS is **three stacked layers**, and you only work on the top one:

```
┌─────────────────────────────────────────────┐
│  LAYER 3 — THE DISTRO   ← we work HERE        │
│  choosing tools, configuring, branding,       │
│  packaging, building the installer            │
├─────────────────────────────────────────────┤
│  LAYER 2 — THE USERLAND   (handed to us)      │
│  the shell, desktop, system services, apps    │
├─────────────────────────────────────────────┤
│  LAYER 1 — THE KERNEL   (handed to us)        │
│  talks to hardware: CPU, disk, network        │
└─────────────────────────────────────────────┘
```

Layers 1 and 2 are **already mined, smelted, and tested** by the Fedora and Linux communities. They hand them to us for free. Fedorite lives entirely in **Layer 3**: deciding *what goes in the box*, *how it behaves*, and *how someone installs it*.

> **🔗 Analogy:** You are not growing the wheat (kernel) or inventing the oven (compilers). You are **opening a restaurant**: choosing the menu, plating the food, and keeping the kitchen running. That is a real, hard, valuable job — but it is *not* farming.

**Why this matters:** it means a small team (or one Architect + one Builder) can genuinely build a distro. The hard part isn't depth (kernel wizardry) — it's **breadth and persistence**.

---

## 🧠 Mental Model #2 — Green ore vs Red ore

Every tool we want falls into one of two buckets. This single distinction shapes the entire project.

- **🟢 Green ore** — the tool is *already* packaged for Fedora. To add it, we just write its name. `dnf` already knows where to find it. (Example: `nmap`.)
- **🔴 Red ore** — the tool is *not* in Fedora's supply. We must mine it ourselves: fetch the source, smelt it into an ingot, and put it on our own shelf. (Example: `sqlmap`.)

```
🟢 green ore  →  just name it      →  done in seconds
🔴 red ore    →  mine + smelt it   →  the real work of the project
```

> **🔗 Analogy:** Green ore is salt already in your pantry — reach for it. Red ore is saffron you must order from a special supplier, store yourself, and keep restocked. A home cook ignores the difference. A *restaurant* sets up **standing supplier contracts** so the saffron always arrives, fresh. Those contracts are what we build.

**Why this matters:** ~80% of the effort in a security distro is dealing with **red ore** — packaging and maintaining tools the base system doesn't carry. Knowing this up front kills false expectations.

---

## 🧠 Mental Model #3 — Two kitchens: build-time vs run-time

When we assemble the system, there are two completely different moments where things can be installed, and they have different powers:

- **Build-time (`%packages` in the blueprint)** — cooks from a *frozen snapshot* of Fedora taken on release day. Reliable, but it only knows packages that existed back then.
- **Run-time / finishing (`%post`, and the live system itself)** — by now the system has its *full, live* supply lines wired up, so it can fetch *anything current*.

> **🔗 Analogy:** Build-time is the **prep kitchen** working from this morning's delivery. Run-time is the **finished restaurant's own kitchen**, which can phone any supplier on demand. If an ingredient is too fresh for this morning's delivery, you add it in the finished kitchen, not in prep.

**Why this matters:** it's *why* some tools must be installed at one stage and not the other. We learned this the hard way (see Expedition 2). The rule: stable things at build-time, fresh/special things at finishing-time.

---

## 🧠 Mental Model #4 — You are running a supply chain, not a toolbox

This is the biggest shift, and the soul of the project.

A beginner thinks: *"I'll install my favorite tools on a system and share it."* That's a **toolbox** — a one-time snapshot that rots the day after you make it.

A distro thinks: *"I'll run a **depot** that smelts tools into ingots, stores them on a shelf, and ships them on rails to every machine — and restocks forever."* That's a **supply chain**.

```
recipe (.spec)  →  Copper Forge (COPR)  →  ingot (.rpm)  →  depot (repo)  →  rail (dnf)  →  miner's machine
      ▲                                                                                          │
      └──────────────── add/update a tool in ONE place ───────────────────────────────────────┘
```

> **🔗 Analogy:** A toolbox is a packed lunch — great today, spoiled tomorrow. A supply chain is a **supermarket**: one place restocks the shelves, and every customer just shops. New product? Put it on the shelf once; everyone can buy it.

**Why this matters:** it's the difference between "a cool ISO someone made once" and "a living distribution people trust for years." Everything in Expedition 3 exists to build this supply chain.

---

## 🧭 The framework that ties it together: GROW

Every decision in Fedorite is made with a four-part frame called **GROW**. It gets its own chapter next ([`01-the-grow-framework.md`](01-the-grow-framework.md)), but in one line:

> **G**oal (where we're headed) → **R**esult (what "done" looks like) → **O**bjective (the honest findings) → **W**riting (the plain-spoken verdict).

---

## How to read this handbook

1. Read these mental models until they feel obvious.
2. Read [`01-the-grow-framework.md`](01-the-grow-framework.md).
3. Then walk the expeditions **in order** — each one is a real chapter of how Fedorite was built, with the actual commands, the actual mistakes, and the lesson from each.
4. Keep [`../GLOSSARY.md`](../GLOSSARY.md) open in another tab. Theme word confusing you? It's one lookup away.

When you finish, you won't just understand Fedorite — **you'll be able to build your own distro.** That's the goal.
