# 📖 The Miner's Dictionary

This is the Rosetta Stone of the Fedorite Mine. Every theme word maps to a real, precise technical concept. When the handbook says "we smelt the ore in the Copper Forge," this table tells you it means "we build an RPM in COPR."

We keep the theme **and** the real term side by side so you learn the craft *and* the actual technology — never one without the other.

---

## ⛏️ Core mining terms

| Theme word | Real technical meaning | One-line explanation |
|---|---|---|
| **Fedorite** (the gem) | A vulnerability / bug | The rare, valuable thing we dig for in a target system. |
| **Fedorite** (the OS) | The Fedora-based distro we build | Our operating system; named for the gem because *its purpose* is to find the gem. |
| **The Mine** | The project + this repository | Everything we're building and the docs that explain it. |
| **Miner** | A user / contributor / us | Anyone who wields the tools or helps build the system. |
| **Mining gear / a pickaxe** | A security tool (nmap, sqlmap…) | The equipment a miner uses to dig for ore. |
| **A vein / a seam of ore** | An attack surface / a class of bug | Where the valuable stuff tends to be found. |
| **The Assay** | Feasibility analysis | Testing a sample to decide if it's worth digging here. |

## 🏭 Building & shipping terms

| Theme word | Real technical meaning | One-line explanation |
|---|---|---|
| **Raw ore** | Source code (e.g. a GitHub tarball) | Unrefined material, not yet usable by the system. |
| **The Copper Forge** | **COPR** (Fedora's build service) | Where we smelt raw ore into ingots. ("COPR" literally sounds like *copper*.) |
| **Smelting / refining** | Building an RPM from source (the `.spec` file) | Turning source into a clean, installable package. |
| **An ingot** | An **RPM package** (`.rpm`) | A refined, ready-to-use unit the system can install. |
| **The recipe / the smelting instructions** | A **`.spec` file** | The exact instructions for turning one ore into one ingot. |
| **The supply depot** | A **package repository** | The shelf where finished ingots are stored for pickup. |
| **The rail line** | **`dnf`** (Fedora's package manager) | How ingots travel from the depot to a miner's machine. |
| **A tool-belt / equipment kit** | A **meta-package** (e.g. `fedorite-tools-web`) | A bundle that says "give me all the gear for this job." |
| **The depot map / claim ticket** | The **`fedorite-release`** package | Tiny package that tells `dnf` where our depot is. |
| **The expedition kit** | The **live ISO** | A fully-equipped, ready-to-go bootable system. |
| **The blueprint** | The **Kickstart file** (`fedorite-live.ks`) | The plan that says exactly what goes into the expedition kit. |
| **The assay office / test shaft** | The **build VM** | A safe, disposable place to dig and smelt without risking your home. |

## 🧭 Process terms

| Theme word | Real technical meaning | One-line explanation |
|---|---|---|
| **An expedition** | A project **phase** | A bounded chunk of work with a clear goal. |
| **Dig depth / a level** | A stage within a phase | How far down a given expedition has reached. |
| **The Handbook** | This documentation | What new miners read to learn the craft. |
| **The Ledger** | The "given vs built" record | Honest accounting of who decided and who did. |
| **Green ore** | A tool already packaged for Fedora | Easy: just name it, `dnf` already has it. |
| **Red ore** | A tool NOT in Fedora's repos | Hard: we must mine and smelt it ourselves. |

---

## 🧰 Real-tool quick reference (no theme, just facts)

| Real thing | What it actually is |
|---|---|
| **Fedora** | The upstream Linux distribution we build on. |
| **livemedia-creator** | The Fedora tool that turns a Kickstart into a live ISO. |
| **Kickstart (`.ks`)** | A text file describing an automated install / image build. |
| **COPR** | "Cool Other Package Repositories" — Fedora's free build & hosting service. |
| **RPM** | Red Hat Package Manager format — Fedora's package file type. |
| **`.spec` file** | The build recipe for an RPM. |
| **`dnf`** | Fedora's package manager (install/update/remove). |
| **meta-package** | An RPM with no files, only dependencies — a bundle. |
| **KDE Plasma** | The desktop environment Fedorite uses (never GNOME). |
| **GPG signing** | Cryptographic proof a package came from us, untampered. |

---

*When in doubt, come back here. The theme is a teaching tool, never a disguise — the real term is always one column away.*
