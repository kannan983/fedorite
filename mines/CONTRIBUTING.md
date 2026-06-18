# ⛏️ Joining the Dig — Contributing to Fedorite

> *Every great mine started with one prospector and grew into a crew. This is how you pick up a pickaxe and dig alongside us.*

Welcome, new miner. Fedorite is open-source and built in the open. Whether you want to add one tool or help shape the whole system, this guide gets you productive without breaking anything.

**Before anything:** read [`minershandbook/00-start-here-mental-models.md`](minershandbook/00-start-here-mental-models.md) and [`GLOSSARY.md`](GLOSSARY.md). Ten minutes there saves you hours here.

---

## 🧠 Mental model: contributions are ingots, not edits

You don't "change Fedorite" by editing a running system. You **forge a new ingot** (a package), or **improve a recipe**, and it flows through the supply chain to everyone. Think in terms of *recipes and ingots*, never *manual tweaks*.

> **🔗 Analogy:** You don't improve the town's bread by sneaking into people's kitchens. You improve the **recipe at the bakery**, and every loaf after that is better. Same here: fix the recipe (`.spec`), not the installed file.

---

## The kinds of contributions (pick your seam)

| You want to… | You'll work on… | Difficulty |
|---|---|---|
| Add a new security tool | a new `.spec` recipe in `packaging/` | 🟡 medium |
| Add a tool to a category | one `Requires:` line in a meta-package | 🟢 easy |
| Fix/update an existing tool | bump version in its `.spec` | 🟢 easy |
| Improve the desktop/ISO | the Kickstart `fedorite-live.ks` | 🟡 medium |
| Improve docs / the handbook | files in `mines/` | 🟢 easy |
| Propose a new category or direction | open a discussion first | 🟠 needs Architect sign-off |

---

## 🥾 Your first dig: add a tool (the full walkthrough)

Let's add a fictional tool `coolscan`. This is the canonical contribution.

### 1. Is it green or red ore?
```bash
dnf list coolscan        # found? it's GREEN — skip to step 4 (just add to a meta)
```
If `dnf` doesn't have it, it's 🔴 red ore — you'll smelt it.

### 2. Write the recipe (`packaging/coolscan.spec`)
Copy `packaging/sqlmap.spec` as your template. Fill in `Name`, `Version`, `Source0` (upstream release URL), `License`, and the `%install` steps. **Watch for upstream rough edges** (ambiguous `#!/usr/bin/env python` shebangs, bundled binaries, etc.) — see how `sqlmap.spec` handles them.

### 3. Smelt it locally first (always test before the public forge)
```bash
spectool -g -R packaging/coolscan.spec      # fetch the source
rpmbuild -ba packaging/coolscan.spec        # build the ingot
# fix any errors the build reports, repeat until it says "Wrote: …rpm"
```

### 4. Add it to a tool-belt (meta-package)
Edit the right `fedorite-tools-*.spec`, add:
```spec
Requires: coolscan
```
and bump that meta-package's `Release:` (so users get it on upgrade).

### 5. Open a Pull Request
Include: the new `.spec`, the meta-package change, and **proof it builds** (paste the `rpmbuild` success line). A maintainer reviews and, once merged, forges it into the public depot via COPR.

> You never push to COPR yourself — that's the maintainers' step. Your job is a clean, building recipe + the meta-package wiring.

---

## ✅ The Miner's Code (contribution standards)

1. **Test before you submit.** A recipe that doesn't build locally isn't ready. Paste the proof.
2. **Pin versions.** Always package a specific release, never "latest." Reproducibility is sacred.
3. **Only package red ore.** Never re-ship a tool Fedora already carries — reference it by name in a meta instead.
4. **Keep the theme in docs.** Code stays plain and technical; *documentation* carries the mining theme + a mental model + an analogy. (See any handbook chapter.)
5. **Be honest in writing.** If something is fragile, half-working, or risky — say so. No-bias reporting is a core project value (see [`ledger/what-you-gave-what-i-built.md`](ledger/what-you-gave-what-i-built.md)).
6. **One ingot per PR.** One tool or one fix at a time — easy to review, easy to revert.
7. **Security & legality.** Fedorite is for *authorized* security testing and education. Don't add malware, backdoors, or anything whose only use is harm.

---

## 🧰 Setting up a forge of your own (dev environment)

You need a Fedora machine or VM (ideally matching our target release):
```bash
sudo dnf install rpm-build rpmdevtools createrepo_c copr-cli git
rpmdev-setuptree         # creates ~/rpmbuild/{SPECS,SOURCES,RPMS,SRPMS}
```
Put recipes in `~/rpmbuild/SPECS`, build with `rpmbuild -ba`, test-install the resulting `.rpm`. That's the entire loop. (Maintainers additionally use `copr-cli` to publish — see the handbook ch. 04.)

---

## How decisions get made

- **Small things** (a tool, a fix, a doc): open a PR — a maintainer reviews.
- **Big things** (a new category, a direction change, dropping a tool): open a **discussion first**. Direction is the Architect's call (see the Ledger); the crew proposes, the Architect steers.

---

## 🗺️ Where to find your way around

| I want to… | Go to… |
|---|---|
| Understand the concepts | [`minershandbook/`](minershandbook/) (read in order) |
| Look up a theme word | [`GLOSSARY.md`](GLOSSARY.md) |
| See how it all fits | [`ARCHITECTURE.md`](ARCHITECTURE.md) |
| Know who decides what | [`ledger/what-you-gave-what-i-built.md`](ledger/what-you-gave-what-i-built.md) |
| Read the recipes | [`../packaging/`](../packaging/) |

---

*Welcome to the crew. Dig well, document honestly, and keep your tools sharp.* ⛏️
