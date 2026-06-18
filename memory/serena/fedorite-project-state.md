# Fedorite — Project State (Serena memory)

**Fedorite** = an open-source, Fedora 44-based security-testing Linux distribution (Kali/Parrot rival, but RPM world). Ships as ONE live ISO: daily-driver capable + hacking tools grouped by category. Theme = MINING / treasure hunting (finding a rare "Fedorite" gem = finding a vulnerability). Project dir: `/home/kannan/Projects/ADK/Fedorite`.

## Roles
- **Kannan** = the Architect (vision, decisions, direction). FAS user `kannan-08`.
- **Claude** = the Builder (implementation, research, packaging).

## Working style (Kannan's rules)
GROW framework (Goal/Result/Objective/Writing). Teach-as-we-go: mental model + analogy every turn. Start basic, build in phases. Mining theme everywhere. KDE Plasma only (NEVER GNOME), stripped down. Concise, no fluff.

## Status by phase (as of 2026-06-18)
- **Phase 1 Feasibility — DONE.** Verdict: feasible. Precedent = Fedora Security Lab (official spin, ships Xfce). Build method chosen: Kickstart → livemedia-creator. Honest reality: 80% of work is tool packaging + maintenance, not image building. No kernel dev needed.
- **Phase 2 First ISO — DONE + boot-confirmed.** Built `Fedorite-Live-KDE-44-x86_64.iso` (2.8GB, hybrid bootable). Booted in QEMU → KDE Plasma 6, liveuser autologin, tools run. Kickstart at `fedorite-live.ks`.
- **Phase 3 Packaging system — DONE + PUBLIC.** Chose Kali-style model: own RPM repo + meta-packages on COPR, native RPMs. Repo LIVE at https://copr.fedorainfracloud.org/coprs/kannan-08/fedorite-tools . Public install proven: `sudo dnf copr enable kannan-08/fedorite-tools && sudo dnf install fedorite-tools-web` (GPG-signed). 
- **Documentation (this turn) — building `mines/` handbook.**

## Build VM
`kannan@192.168.122.61` pw `1812`, Fedora 44, 8 core/10GB/150GB. Drive via pexpect helpers: `/tmp/vmrun.py` (run cmd), `/tmp/vmput.py` (push file), `/tmp/vmget.py` (pull file). copr-cli token in VM `~/.config/copr` (expires 2026-12-15).

## Packaging assets (in `packaging/`)
- `fedorite-live.ks` — the kickstart (self-contained).
- `sqlmap.spec` — native RPM of sqlmap (needs shebang fix: `find ... sed '1s@#!/usr/bin/env python$@#!/usr/bin/python3@'`).
- `fedorite-tools-web.spec` — meta-package (Requires: sqlmap ffuf gobuster nuclei whatweb).
- `fedorite-release.spec` — ships /etc/yum.repos.d/fedorite.repo (now points at COPR, gpgcheck=1).
- `fedorite.repo` — production repo config.

## Build/packaging gotchas learned (CRITICAL — don't re-hit)
1. spin-kickstarts retired in F44 → self-contained kickstart.
2. NO `text`/display-mode directive in kickstart (livemedia-creator forbids).
3. livemedia-creator `--no-virt` does NOT honor kickstart `updates` repo during %packages depsolve → updates-only pkgs (nuclei) install in %post via dnf.
4. Use explicit `--baseurl` (fast mirror) not mirrorlist/metalink for kickstart repos.
5. Don't enable display manager via `services --enabled=sddm` (fatal on exit≠0) → symlink `/etc/systemd/system/display-manager.service` in %post.
6. Boot pkgs needed in %packages: grub2-pc-modules grub2-tools grub2-tools-extra grub2-efi-x64 grub2-efi-x64-cdboot shim-x64 efibootmgr.
7. Build needs SELinux Permissive (`setenforce 0`, resets on reboot); `--resultdir` must NOT pre-exist.
8. Reboot VM for clean slate when orphan anaconda/lmc mounts pile up.
9. Fedora shebang check forbids ambiguous `#!/usr/bin/env python` in RPMs.
10. Confirmed F44-repo day-1 tools: nmap masscan subfinder dnsenum whatweb dnsx ffuf gobuster. nuclei=updates-only. NOT in F44: naabu, assetfinder, wfuzz.

## dnf semantics (for Kannan)
`sudo dnf upgrade` updates EVERYTHING (OS+tools). Adding a tool = package RPM + add Requires to meta + bump meta version → users' `dnf upgrade` pulls new meta which pulls new tool. Meta = install convenience + grouping, not a custom upgrade trigger.

## Mining theme vocabulary
Fedorite=the rare gem/the OS (also = a found vuln). The Mine=`mines/` workspace. Miners=us/contributors/users. Miner's Handbook=learning docs. Tools=mining gear. Ore/veins=bugs to find. COPR="Copper Forge" (smelter: source→RPM ingots). RPMs=ingots/minecarts. Repo=supply depot/trading post. dnf=the rail line. Meta-packages=tool-belts/equipment kits. ISO=fully-equipped expedition kit. Build VM=the assay office/test shaft. Phases=expeditions/dig depths.

## Goal
Wire repo into ISO (next), package more tools, then Kannan installs on a VM for a 3-month test → daily driver once stable. Will be hosted on Kannan's website as a project, with blog + outside developers → docs must be public-grade.
