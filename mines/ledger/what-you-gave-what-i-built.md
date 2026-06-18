# 🧾 The Ledger — What Was Given, What Was Built

> *In a real mine, the prospector who owns the claim and the crew who swing the picks are different people — and an honest ledger keeps both proud and accountable. This file records who decided what, and who built what, with no blurring.*

Fedorite is built by two roles:

- **🧭 The Architect — Kannan.** Owns the vision, the constraints, every real decision, and the direction. Says *what* and *why*.
- **⛏️ The Builder — Claude.** Does the research, implementation, packaging, and testing. Says *how*, and reports the honest reality back.

This separation is deliberate. It's what lets a personal vision grow into a public project other developers can join.

---

## 🧭 What the Architect gave (decisions & direction)

These are Kannan's calls. The Builder did not invent these; it executed them.

| # | The decision / input | Impact |
|---|---|---|
| 1 | **The vision:** a Fedora-based, open-source security distro — daily-driver *and* hacking platform, one ISO | The entire project's reason to exist |
| 2 | **Fedora as the base** (not Debian/Arch) | Defines the whole technical world (RPM, dnf, kickstart) |
| 3 | **"Teach me as we build"** — mental model + analogy every step | Why this handbook exists at all |
| 4 | **The GROW framework** (Goal/Result/Objective/Writing) + work in phases | How every decision is structured and recorded |
| 5 | **"Give me the no-bias reality"** | Forced honest feasibility, real dry-runs, real risk-flagging |
| 6 | **Hard rule: KDE Plasma only, stripped — never GNOME** | The desktop identity of Fedorite |
| 7 | **Day-1 scope:** Information Gathering + Web App Hacking | Kept the first dig small and focused |
| 8 | **Build in a disposable VM, never the host** | Safety discipline; saved the real machine |
| 9 | **Target Fedora 44; match build env to target** | Avoided version-mismatch failures |
| 10 | **"Make it one `dnf`-style system"** — the meta-package idea | Drove the entire Copper Forge (repo + meta-packages) |
| 11 | **COPR + native RPMs** (over pipx/go wrappers) | The professional, maintainable packaging path |
| 12 | **The mining theme** + this documentation effort | The project's identity and its public-readiness |
| 13 | **Goal: 3-month VM test → daily driver; host publicly + blog + invite devs** | The project's destiny and quality bar |

---

## ⛏️ What the Builder built (execution)

These are the things the Builder researched, wrote, ran, and verified — all in service of the decisions above.

| Area | What was built | Where it lives |
|---|---|---|
| **Feasibility** | Researched Fedora tooling, confirmed Fedora Security Lab precedent, mapped the green/red reality | Handbook ch. 02 |
| **The blueprint** | `fedorite-live.ks` — the self-contained Kickstart for the ISO | `packaging/fedorite-live.ks` |
| **The ISO** | Drove `livemedia-creator` through 7 failures to a bootable ISO | `Fedorite-Live-KDE-44-x86_64.iso` |
| **The sqlmap ingot** | `sqlmap.spec` — native RPM recipe (incl. the shebang fix) | `packaging/sqlmap.spec` |
| **The tool-belt** | `fedorite-tools-web.spec` — the web-hacking meta-package | `packaging/fedorite-tools-web.spec` |
| **The claim ticket** | `fedorite-release.spec` + `fedorite.repo` — wires `dnf` to our depot | `packaging/` |
| **The public depot** | Set up COPR, built + published all packages, GPG-signed | `copr.fedorainfracloud.org/coprs/kannan-08/fedorite-tools` |
| **Verification** | Boot-tested the ISO; proved public `dnf install` + `dnf upgrade` | Handbook ch. 03–04 |
| **This handbook** | The whole `mines/` documentation set | `mines/` |

---

## 🧠 Mental model: prospector and crew

> **🔗 Analogy:** The Architect holds the **claim** and reads the **map** — deciding which mountain, which seam, which standards. The Builder is the **crew** — sinking the shaft, running the forge, and reporting back: *"the rock here is poor"* or *"we struck a clean vein."* Neither role works without the other. The Architect's authority is *direction*; the Builder's duty is *honest execution*.

**The non-negotiable:** the Builder must always report the **unbiased reality** — including bad news — so the Architect's decisions are made on true ground. That rule is what keeps this ledger trustworthy.

---

## How this ledger is used

- **For onboarding developers:** new contributors read this to understand the project's *decision history* — not just the code, but the *why* behind it.
- **For the blog / public project:** it tells the honest story of how a solo idea was architected into a real system.
- **It updates every expedition.** When a new major decision is made, it's added under "Architect"; when it's built, it's added under "Builder."

*Last updated: end of Expedition 3 (the Copper Forge) + the documentation effort.*
