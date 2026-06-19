---
name: fedorite-project
description: "Fedorite — Kannan's Fedora-based security-testing distro project (Kali/Parrot rival, RPM world)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 7ebceb29-a620-451e-987a-2a1a80a1e6a5
---

**Fedorite** = a Fedora-based, open-source security-testing distro (Kali/Parrot-style) that ships as ONE downloadable live ISO: daily-driver capable + hacking tools grouped by category. Project dir: `/home/kannan/Projects/ADK/Fedorite` (not yet a git repo).

Working style Kannan asked for: GROW framework (Goal/Result/Objective/Writing), teach-as-we-go with a **mental model** + **analogy** section each turn, start from basics, build in phases, save tokens.

**THEME = MINING/treasure-hunting** (must be followed everywhere). Fedorite = rare gem we mine = also a found vulnerability. COPR = "Copper Forge" (smelter: source→RPM ingots). RPMs=ingots, repo=supply depot, dnf=rail line, meta-packages=tool-belts, ISO=expedition kit, build VM=assay office, phases=expeditions. Kannan=Architect, Claude=Builder.
**Docs live in `mines/`** (project dir): `mines/minershandbook/` (step-by-step learning handbook, multipart, amateur→expert), `mines/ledger/what-you-gave-what-i-built.md` (Architect vs Builder), `mines/ARCHITECTURE.md`, `mines/CONTRIBUTING.md`, `mines/GLOSSARY.md`, and `mines/museum/` (PUBLIC face: blog drafts, brand, screenshots, site plan). Update docs stage-by-stage. Will be hosted publicly + blog + outside devs → public-grade. Goal: 3-month VM test → daily driver.

**Brand identity = the REAL mineral fedorite** (see Serena memory `fedorite-brand-identity` + `mines/museum/`). Palette mined from real colors: rose `#E06B8B` (accent), pearl `#F1EBE9` (text), shaft `#14161C` (dark bg). Dark-first. Tagline "Find the hidden structure." Nerd lore: named for Fedorov (230 space groups); sheet-silicate = layers. NEVER invent mineral facts (e.g. Mohs hardness unknown).

**Locked decisions (Phase 1 complete):**
- Build method: Kickstart → `livemedia-creator` (lorax package).
- Base: Fedora + inherit the `@security-lab` comps group for tools; build our OWN stripped KDE Plasma 6 desktop (`@^kde-desktop-environment` + minus-excludes). Fedora Security Lab itself ships Xfce — we do NOT use its desktop.
- **Hard rule: KDE Plasma 6 only, stripped down. NEVER GNOME.**
- Day-1 tool groups: Information Gathering + Web App Hacking.
- Tool reality: ~12 day-1 tools are 🟢 in Fedora repos (nmap, masscan, subfinder, dnsenum, whatweb, dnsx, naabu, assetfinder, ffuf, gobuster, nuclei, wfuzz). The rest (sqlmap, Burp, ZAP, amass, theHarvester, recon-ng, gau, waybackurls, feroxbuster, dalfox, arjun, httpx) are 🔴 NOT packaged — need a build-time layering script via go install / pipx / cargo / JAR / Flatpak, with PINNED versions (Phase 3). ProjectDiscovery tools: use `pdtm`.
- Biggest risks flagged: Secure Boot signing (custom kernels aren't Fedora-signed); red-tool maintenance burden.

**Phase map:** 1 Feasibility(done) → 2 First bootable ISO DONE → 3 Red-tool layering script → 4 Branding/defaults/variants → 5 CI/signing/hosting → 6 community contribution model.

**Phase 2 COMPLETE (2026-06-18):** Built a working bootable ISO. Target = Fedora 44. Build VM = libvirt/KVM at kannan@192.168.122.100 (pw 1812), F44, 4 vCPU/8GB/40GB. Tool to drive it: pexpect helpers /tmp/vmrun.py (run cmd) and /tmp/vmput.py (scp). Kickstart lives at `/home/kannan/Projects/ADK/Fedorite/fedorite-live.ks` (canonical local copy) and on VM at ~/fedorite/. Build cmd: `livemedia-creator --ks fedorite-live.ks --no-virt --make-iso --iso-only --project Fedorite --releasever 44 --volid Fedorite-44 --resultdir ~/fedorite/result --tmp /var/tmp`. Output: `~/fedorite/result/Fedorite-Live-KDE-44-x86_64.iso` (2.8GB, hybrid bootable). Confirmed installable day-1 tools (in F44 base repo): nmap, masscan, subfinder, dnsenum, whatweb, dnsx, ffuf, gobuster. nuclei via %post. DROPPED (NOT in F44): naabu, assetfinder, wfuzz.

**Build gotchas learned (don't re-hit):** (1) spin-kickstarts retired in F44 → self-contained ks. (2) NO `text`/display-mode directive — livemedia-creator forbids it. (3) livemedia-creator `--no-virt` does NOT honor the kickstart `updates` `repo` line during %packages depsolve → updates-only pkgs (e.g. nuclei) must be installed in %post via `dnf`. (4) Use explicit `--baseurl` (fast mirror fedora.mirror.net.in), not mirrorlist/metalink, for repos. (5) Don't enable display manager via `services --enabled=sddm` (fatal on exit≠0) → symlink `/etc/systemd/system/display-manager.service` in %post. (6) Must include boot pkgs in %packages: grub2-pc-modules grub2-tools grub2-tools-extra grub2-efi-x64 grub2-efi-x64-cdboot shim-x64 efibootmgr. (7) Build needs SELinux Permissive (`setenforce 0`, resets on reboot) + `--resultdir` must NOT pre-exist. (8) Reboot VM for clean slate when orphan anaconda/lmc mounts pile up. Live env wired via `livesys-scripts` pkg: set `livesys_session=kde` in /etc/sysconfig/livesys + enable livesys.service/livesys-late.service.

**Phase 2 boot-test CONFIRMED (2026-06-18):** ISO booted in QEMU/KVM → KDE Plasma 6 desktop, liveuser autologin worked, Konsole + ffuf/tools run. Pipeline fully proven. Kannan deleted the Phase-2 build VM; building a fresh one for Phase 3.

**Phase 3 ARCHITECTURE DECIDED + PROVEN (2026-06-18):** Kannan chose the Kali-style model = own RPM repo + meta-packages, hosted on COPR (start), proper NATIVE RPMs (not pipx/go wrappers). New build VM: kannan@192.168.122.61 (pw 1812), F44, 8 core/10GB/150GB. Packaging toolchain installed (rpm-build rpmdevtools createrepo_c copr-cli). Spec files live at `/home/kannan/Projects/ADK/Fedorite/packaging/` (sqlmap.spec, fedorite-tools-web.spec, fedorite-release.spec, fedorite.repo). PROVEN end-to-end on VM with a LOCAL repo (/opt/fedorite-repo via createrepo_c): built sqlmap RPM + fedorite-tools-web meta + fedorite-release, then `dnf install fedorite-tools-web` pulled sqlmap from our repo + ffuf/gobuster/nuclei/whatweb from Fedora, and `dnf upgrade --refresh sqlmap` upgraded 1.10.6-1→-2 from our repo. Packaging lesson: sqlmap needed shebang fix in %install (`find ... sed '1s@#!/usr/bin/env python$@#!/usr/bin/python3@'`) — Fedora forbids ambiguous `env python`. Meta-package model: `fedorite-tools-web` Requires the tools; `fedorite-release` ships /etc/yum.repos.d/fedorite.repo. Architecture spectrum discussed: Level 2 (repo+RPMs+metas) chosen over pipx-wrapper hacks.

**Key dnf semantics for Kannan:** `sudo dnf upgrade` updates EVERYTHING (OS+tools). Adding a tool = package RPM + add `Requires:` to meta + bump meta version → users' `dnf upgrade` pulls new meta which pulls new tool. Meta-package = install convenience + grouping, not a custom upgrade trigger.

**COPR LIVE + PUBLIC (2026-06-18):** Repo published at https://copr.fedorainfracloud.org/coprs/kannan-08/fedorite-tools (FAS user kannan-08; copr-cli token in ~/.config/copr on VM, expires 2026-12-15). All 4 builds succeeded (sqlmap 1.10.6-2, fedorite-tools-web 1.0-1, fedorite-release 44-2 with production COPR repo + gpgcheck=1). VERIFIED public path on a cleaned VM: `sudo dnf copr enable kannan-08/fedorite-tools && sudo dnf install fedorite-tools-web` → pulled sqlmap+meta from COPR (GPG-signed by COPR key, auto-imported), green tools from Fedora. sqlmap runs 1.10.6#stable. THE FULL DNF-NATIVE DISTRIBUTION SYSTEM WORKS. Build SRPM then `copr-cli build --nowait fedorite-tools <srpm>` to publish. Production fedorite.repo (in packaging/) points at COPR URL with gpgkey.

**Exp 4 Wiring the Depot — DONE (2026-06-19):** Kickstart %post now `dnf copr enable kannan-08/fedorite-tools` + installs fedorite-release + fedorite-tools-web FROM COPR (verified in %post log). Forged **dalfox 3.1.0** — SURPRISE: dalfox v3 is RUST now (not Go), needs rustc>=1.93 (F44 has 1.96), uses rustls+ring (no openssl). COPR build chroots have NO network → fixed via `copr-cli modify fedorite-tools --enable-net on`. Added dalfox to fedorite-tools-web (bumped 1.0→1.1); proven `dnf upgrade` auto-pulls dalfox. New depot-wired ISO built (boot.iso on VM .61, not yet pulled/boot-tested). Handbook ch 05 written. See Serena memory `fedorite-project-state` (most current).

**Next step:** harden forge (vendor deps for hermetic builds), package recon tool-belt (fedorite-tools-recon), then 3-month daily-driver test. Optional: COPR group "fedorite" for branded URL; pull+boot-test the new depot-wired ISO.
OLD: COPR handoff (needs Kannan's Fedora FAS login + copr-cli token) to make repo public; then swap fedorite.repo baseurl to COPR URL + gpgcheck=1; then package remaining red tools (one Go tool next to show native Go RPM); then wire fedorite-release into the ISO kickstart. Original red-tool layering note below still applies for tool list.

**Old next step (Phase 3):** build the red-tool layering (sqlmap, Burp, ZAP, amass, theHarvester, gau, waybackurls, feroxbuster, dalfox, arjun, PD-httpx via go/pipx/cargo/JAR/flatpak with pinned versions) + branding/menus.
