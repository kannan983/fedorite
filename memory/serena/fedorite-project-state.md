# Fedorite — Project State (Serena memory)

**Fedorite** = open-source, Fedora 44-based security-testing distro (Kali/Parrot rival, RPM world). One live ISO: daily-driver KDE + categorized hacking tools. Theme = MINING (Fedorite gem = a found vulnerability; COPR = "Copper Forge"). Dir: `/home/kannan/Projects/ADK/Fedorite`. Public GitHub (private repo): github.com/krisk248/fedorite.

## Roles
- **Kannan** = Architect (vision/decisions). FAS user `kannan-08`.
- **Claude** = Builder (implementation/research/packaging).

## Working style
GROW framework (Goal/Result/Objective/Writing). Teach with mental model + analogy each turn. Phases = "expeditions". Mining theme everywhere. KDE Plasma only (NEVER GNOME), stripped. No-bias reality.

## Status (as of 2026-06-19)
- **Exp 1 Feasibility — DONE.** Precedent: Fedora Security Lab. Method: Kickstart→livemedia-creator. 80% of work = tool packaging/maintenance.
- **Exp 2 First ISO — DONE + boot-confirmed.** `Fedorite-Live-KDE-44-x86_64.iso`, KDE Plasma 6, liveuser autologin.
- **Exp 3 Copper Forge — DONE + PUBLIC.** COPR repo LIVE: copr.fedorainfracloud.org/coprs/kannan-08/fedorite-tools. `sudo dnf copr enable kannan-08/fedorite-tools && sudo dnf install fedorite-tools-web` works (GPG-signed).
- **Exp 4 Wiring the Depot — DONE + verified (2026-06-19).** ISO %post now does `dnf copr enable` + installs fedorite-release + fedorite-tools-web FROM our COPR (proven in %post log). Forged **dalfox 3.1.0** (Rust, see below), added to fedorite-tools-web meta (bumped 1.0→1.1), proven it flows to users via `dnf upgrade` (dalfox auto-installed). New depot-wired ISO built (boot.iso on VM, not yet pulled to host/boot-tested this round).

## Build VM
`kannan@192.168.122.61` pw `1812`, F44, 8 core/10GB/150GB. Has BOTH packaging tools AND ISO build tools (lorax/anaconda-tui/livesys-scripts installed this session). pexpect helpers: `/tmp/vmrun.py`, `/tmp/vmput.py`, `/tmp/vmget.py` (HOST=.61). copr-cli token in VM `~/.config/copr` (expires 2026-12-15). COPR project now has **--enable-net on** (for Rust/Go builds that fetch deps).

## Packaging assets (`packaging/`)
- `fedorite-live.ks` — kickstart, NOW depot-wired (%post: copr enable + install fedorite-release + fedorite-tools-web; added dnf-plugins-core to %packages).
- `sqlmap.spec` (Python, shebang fix), `dalfox.spec` (Rust/cargo, `cargo build --release --locked`, BuildRequires cargo+gcc, debug_package %{nil}), `fedorite-tools-web.spec` (meta, v1.1 now Requires sqlmap+dalfox+ffuf+gobuster+nuclei+whatweb), `fedorite-release.spec` (v44-2, ships COPR .repo gpgcheck=1), `fedorite.repo`.

## Gotchas learned (don't re-hit)
1. spin-kickstarts retired F44 → self-contained ks. 2. NO `text` display-mode in ks. 3. livemedia-creator --no-virt %packages depsolve ignores extra repos → install updates-only/COPR pkgs in %post. 4. Use explicit --baseurl (mirror) not mirrorlist/metalink for ks repos. 5. Don't enable DM via `services --enabled=sddm` (fatal) → symlink display-manager.service in %post. 6. Boot pkgs in %packages: grub2-pc-modules grub2-tools grub2-tools-extra grub2-efi-x64 grub2-efi-x64-cdboot shim-x64 efibootmgr. 7. Build needs SELinux Permissive (setenforce 0, resets on reboot); --resultdir must NOT pre-exist. 8. Reboot VM for clean slate when orphan anaconda/mounts pile up. 9. Fedora forbids ambiguous `#!/usr/bin/env python` in RPMs. 10. F44 base repo day-1 tools: nmap masscan subfinder dnsenum whatweb dnsx ffuf gobuster; nuclei=updates-only; NOT in F44: naabu/assetfinder/wfuzz. 11. **COPR build chroots have NO network by default** → vendor deps OR `copr-cli modify <proj> --enable-net on`. 12. **Verify tool language on the real source** — dalfox v3 is Rust (was Go); needs rustc>=1.93 (F44 has 1.96).

## dnf semantics
`sudo dnf upgrade` updates EVERYTHING. Add tool = package RPM → COPR build → add `Requires:` to meta + bump meta version → users' `dnf upgrade` pulls new meta → pulls new tool. (PROVEN with dalfox.)

## Docs = `mines/` (public-grade, mining theme)
`mines/README.md`, `GLOSSARY.md`, `minershandbook/00-05` (05 = Exp 4 depot wiring), `ledger/what-you-gave-what-i-built.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `museum/` (lore, brand/palette, blog, screenshots). Brand from real mineral (see memory `fedorite-brand-identity`).

## Next
Harden forge (vendor deps for hermetic builds), package recon tool-belt (fedorite-tools-recon meta + recon tools), then 3-month daily-driver test → stable.
