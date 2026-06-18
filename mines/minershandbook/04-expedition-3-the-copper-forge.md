# 04 · Expedition 3 — The Copper Forge (Packaging & the Public Repo)

> *Anyone can hand a friend a tool. A civilization builds a forge, casts standard ingots, and ships them on rails to every town. This expedition is where Fedorite stopped being a toolbox and became a supply chain.*

---

## 🧠 Mental model for this expedition

Recall **Mental Model #4**: *you are running a supply chain, not a toolbox.* Here we built every link:

```
recipe (.spec) → Copper Forge (COPR) → ingot (.rpm) → depot (repo) → rail (dnf) → miner's machine
      ▲                                                                                  │
      └─────────────── add/update a tool in ONE place ──────────────────────────────────┘
```

> **🔗 Analogy:** Before this, we shopped at five different corner stores (`dnf`, `pipx`, `go`, `cargo`, JARs), each with different hours. The forge put **everything on the shelves of one supermarket** (our repo). Customers shop once, at one counter (`dnf`). Restocking is *our* back-office job, invisible to them.

---

## The GROW for Expedition 3

- **G — Goal:** A single way to install and update *all* Fedorite tools — `dnf`, like everything else.
- **R — Result:** A public, GPG-signed package repository; `dnf install fedorite-tools-web` works for anyone on Fedora.
- **O — Objective:** Red tools must be packaged as RPMs once; after that they behave like green tools forever. COPR removes the build/host pain.
- **W — Writing:** Done and **public** — `copr.fedorainfracloud.org/coprs/kannan-08/fedorite-tools`.

---

## The four ingots we forged

A working supply chain needs four kinds of thing. We built one of each:

| Ingot | Real package | Its job |
|---|---|---|
| **The claim ticket** | `fedorite-release` | Tells `dnf` where our depot is (ships the `.repo` file). Baked into the ISO. |
| **A refined tool** | `sqlmap` (RPM) | A red tool, smelted once, now `dnf`-native forever. |
| **A tool-belt** | `fedorite-tools-web` | A meta-package: "give me the whole web-hacking kit." |
| **(the depot itself)** | COPR | Builds + hosts + signs the ingots. |

---

## Step 1 — Smelting one red ore (`sqlmap` → an ingot)

`sqlmap` is 🔴 red ore: not in Fedora. We wrote a **recipe** (`sqlmap.spec`) — the instructions to turn its source tarball into an RPM. The essential shape:

```spec
Name:    sqlmap
Version: 1.10.6
Summary: Automatic SQL injection and database takeover tool
License: GPL-2.0-only
Source0: https://github.com/sqlmapproject/sqlmap/archive/refs/tags/%{version}.tar.gz
BuildArch: noarch
Requires: python3

%prep
%autosetup -n sqlmap-%{version}

%install
# install upstream's runnable tree, then a thin launcher on PATH
mkdir -p %{buildroot}%{_datadir}/sqlmap
cp -a . %{buildroot}%{_datadir}/sqlmap/
# Fedora forbids ambiguous "#!/usr/bin/env python" — make shebangs explicit:
find %{buildroot}%{_datadir}/sqlmap -name '*.py' \
  -exec sed -i '1s@^#!/usr/bin/env python$@#!/usr/bin/python3@' {} +
# launcher:
printf '#!/bin/sh\nexec /usr/bin/python3 %{_datadir}/sqlmap/sqlmap.py "$@"\n' \
  > %{buildroot}%{_bindir}/sqlmap
chmod 0755 %{buildroot}%{_bindir}/sqlmap

%files
%{_datadir}/sqlmap/
%{_bindir}/sqlmap
```

Built with `rpmbuild -ba sqlmap.spec` → `sqlmap-1.10.6-1.fc44.noarch.rpm`.

> **🪨 Crack we hit:** the build *failed* on Fedora's **shebang check** — sqlmap's scripts said `#!/usr/bin/env python` (ambiguous: py2 or py3?). Modern Fedora refuses this. The one-line `sed` above (in `%install`) fixes every script. **Lesson: a green tool "just works"; smelting a red tool means filing off upstream's rough edges.**

---

## Step 2 — The tool-belt (`fedorite-tools-web` meta-package)

A meta-package has **no files** — it's a shopping list:

```spec
Name:    fedorite-tools-web
Summary: Fedorite web application hacking tool collection
BuildArch: noarch
Requires: sqlmap
Requires: ffuf
Requires: gobuster
Requires: nuclei
Requires: whatweb
%description
Installs the curated web-app hacking kit.
%files
# intentionally empty
```

Install it → `dnf` pulls in every listed tool (each from the right shelf: `sqlmap` from us, the rest from Fedora).

---

## Step 3 — The claim ticket (`fedorite-release`)

Tiny package that drops one file, `/etc/yum.repos.d/fedorite.repo`, telling `dnf` where our depot lives:

```ini
[fedorite]
name=Fedorite Tools - $basearch
baseurl=https://download.copr.fedorainfracloud.org/results/kannan-08/fedorite-tools/fedora-$releasever-$basearch/
enabled=1
gpgcheck=1
gpgkey=https://download.copr.fedorainfracloud.org/results/kannan-08/fedorite-tools/pubkey.gpg
```

Installing this one package is *all* a machine needs for `dnf install fedorite-tools-*` and `dnf upgrade` to find Fedorite tools forever. We'll bake it into the ISO.

---

## Step 4 — Firing up the Copper Forge (COPR)

We proved the whole chain locally first (a `createrepo_c` directory as a fake depot), *then* went public on **COPR** — Fedora's free service that **builds, hosts, and GPG-signs** RPMs.

```bash
# one-time: authenticate (token in ~/.config/copr)
copr-cli create fedorite-tools --chroot fedora-44-x86_64
# forge each ingot in a clean room and ship it to the public depot:
copr-cli build fedorite-tools sqlmap-1.10.6-2.fc44.src.rpm
copr-cli build fedorite-tools fedorite-tools-web-1.0-1.fc44.src.rpm
copr-cli build fedorite-tools fedorite-release-44-2.fc44.src.rpm
```

All builds succeeded. The repo went **public and signed**.

---

## The proof — anyone on Fedora, two commands

```bash
sudo dnf copr enable kannan-08/fedorite-tools
sudo dnf install fedorite-tools-web
#   sqlmap   ← copr:...:kannan-08:fedorite-tools   (GPG-verified)
#   ffuf, gobuster, nuclei, whatweb  ← from Fedora
#   Complete!
```

And the update we all came for:
```bash
sudo dnf upgrade           # updates the OS AND every Fedorite tool, together
```
We proved it by publishing a new `sqlmap` build and watching `dnf upgrade` move `1.10.6-1 → 1.10.6-2` from our depot.

---

## ⚖️ One honest correction (no bias)

`dnf upgrade fedorite-tools` alone only upgrades the *meta-package itself*. The command that refreshes **all** your tools is plain **`sudo dnf upgrade`** (it updates everything from every enabled shelf, ours included). The meta-package's real jobs are: **(1)** one-command install of a whole category, and **(2)** auto-adding *new* tools when we bump it (a new `Requires:` line flows to every machine on their next upgrade). That's the accurate model.

---

## How we add a new tool now (the whole point)

```
1. Write its .spec recipe                    (smelt the ore)
2. copr-cli build fedorite-tools <srpm>      (forge the ingot, ship to depot)
3. Add one `Requires:` line to the meta + bump its version
4. Every machine gets it on the next `dnf upgrade`.   New ISOs bake it in.
```

One edit, one place — exactly the Architect's requirement.

---

## The lesson from Expedition 3

> **The day you run a depot instead of a toolbox is the day you have a distribution.** Packaging a red tool is front-loaded, one-time pain; after that `dnf` owns it like any native package — install, update, remove, signed and trusted. This supply chain is the difference between "a cool ISO someone made once" and "a system people rely on for years."

You've now read how Fedorite was built end to end. For *how it all fits together at a glance*, see [`../ARCHITECTURE.md`](../ARCHITECTURE.md). To help dig, see [`../CONTRIBUTING.md`](../CONTRIBUTING.md).
