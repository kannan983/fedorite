# Fedorite — Master Project State (Serena) — checkpoint 2026-06-20

**Fedorite** = open-source, Fedora 44-based security-testing distro (Kali/Parrot rival, RPM world). One live ISO: daily-driver KDE + categorized hacking tools, all from our own signed package repo. Theme = MINING (Fedorite gem = a found vulnerability; COPR = "Copper Forge"). Dir: `/home/kannan/Projects/ADK/Fedorite`. Public GitHub (private): github.com/krisk248/fedorite — ALL committed + synced (6 commits, latest dd62828).

## Roles & style
Kannan = Architect (vision/decisions, FAS `kannan-08`). Claude = Builder. GROW framework; teach with mental model + analogy each turn; mining theme everywhere; KDE Plasma only (NEVER GNOME), stripped; no-bias reality.

## ✅ DONE (the live ISO is daily-driver-ready)
The ISO does the full journey: **auto-boots "Start Fedorite" → autologin → rose-branded KDE Plasma 6 → full fedorite-tools belt from signed COPR depot → "Install to Hard Drive" (Anaconda) for persistent install.**
- Exp1 Feasibility, Exp2 first bootable ISO, Exp3 Copper Forge (public COPR repo), Exp4 depot wired into ISO + forged dalfox, Exp5 polish (recon/everything belts, 3 boot/login/UI fixes, theme, installer).
- Public install works: `sudo dnf copr enable kannan-08/fedorite-tools && sudo dnf install fedorite-tools-web` (GPG-signed).

## Build VM (.61)
`kannan@192.168.122.61` pw `1812`, F44, 8core/10GB/150GB. Has ISO build tools (lorax/anaconda-tui/livesys-scripts) + packaging tools (rpm-build, copr-cli) + the COPR repo enabled. Helpers on host: `/tmp/vmrun.py` `/tmp/vmput.py` `/tmp/vmget.py` (HOST=.61) and the originals committed in repo `scripts/`. copr-cli token in VM `~/.config/copr` (expires 2026-12-15). COPR project has `--enable-net on` (Rust/Go builds fetch deps).

## Packaging assets (`packaging/`)
- `fedorite-live.ks` — kickstart. %packages: @core @standard @base-x @hardware-support @kde-desktop + sddm/konsole/dolphin/kate/plasma-nm + boot pkgs (grub2-pc-modules grub2-tools grub2-tools-extra grub2-efi-x64 grub2-efi-x64-cdboot shim-x64 efibootmgr) + dracut-live livesys-scripts syslinux dnf-plugins-core **anaconda-live** + recon greens. %post: copr enable + `dnf install fedorite-release fedorite-tools fedorite-kde-theme`; sddm display-manager symlink; set-default graphical; SDDM autologin drop-in /etc/sddm.conf.d/99-fedorite-autologin.conf (User=liveuser Session=plasma); remove plasma-welcome; livesys_session=kde + enable livesys.
- RPM specs (all on COPR kannan-08/fedorite-tools): `sqlmap.spec` (Python, shebang fix), `dalfox.spec` (Rust/cargo --locked, BuildRequires cargo+gcc, debug_package %nil), `fedorite-tools-web.spec` (v1.1 Requires sqlmap dalfox ffuf gobuster nuclei whatweb), `fedorite-tools-recon.spec` (nmap masscan subfinder dnsenum dnsx whatweb), `fedorite-tools.spec` (everything = web+recon), `fedorite-release.spec` (v44-2, COPR .repo gpgcheck=1), `fedorite-kde-theme.spec` (wallpaper + Fedorite.colors + apply-theme autostart; sources in packaging/fedorite-kde-theme/).

## scripts/ (build pipeline)
- `bootshot.py` — headless QEMU+KVM auto-screenshot harness (HOST has KVM/magick). `[--grub-pick] [--sddm-login] t1 t2...`. The fast-feedback tool for boot/login/UI.
- `fix-iso-boot.sh` — xorriso post-process: set GRUB default="0" (Start Fedorite) in /EFI/BOOT/grub.cfg + /boot/grub2/grub.cfg. **Write output to kannan-owned disk path (/home/kannan/), NOT /tmp (tmpfs 4.9G) or result/ (root-owned).**
- vmrun/vmput/vmget.py (pexpect SSH/scp helpers).

## Build→verify pipeline
1. edit `fedorite-live.ks`. 2. on VM .61: `setenforce 0`; `rm -rf ~/fedorite/result`; `livemedia-creator --ks ~/fedorite/fedorite-live.ks --no-virt --make-iso --iso-only --project Fedorite --releasever 44 --volid Fedorite-44 --resultdir ~/fedorite/result --tmp /var/tmp` (~15-20min, squashfs is the long part). 3. `bash fix-iso-boot.sh ~/fedorite/result/boot.iso /home/kannan/Fedorite-Live-KDE-44-x86_64.iso`. 4. pull to host with vmget, `python3 scripts/bootshot.py <iso> /tmp/shots [flags] times` → Read PNGs.

## Gotchas (don't re-hit) — see also fedorite-dev-workflow-and-findings
spin-kickstarts retired; no `text` in ks; livemedia-creator --no-virt %packages depsolve ignores extra repos (install updates-only/COPR pkgs in %post); explicit --baseurl not mirrorlist for ks repos; don't enable DM via services (symlink display-manager.service); boot pkgs needed; SELinux Permissive for build; resultdir must not pre-exist; reboot VM if orphan procs; Fedora forbids ambiguous `#!/usr/bin/env python`; COPR chroots have NO network (use --enable-net or vendor); verify tool LANGUAGE on real source (dalfox v3=Rust not Go); GRUB default=1=media-check (fix to 0); SDDM autologin needs explicit Session=plasma; home dir 750 blocks libvirt qemu reading ISO → put ISO in /var/lib/libvirt/images + restorecon.

## Docs = `mines/` (public-grade, mining theme)
README, GLOSSARY, minershandbook/00-06, ledger/, ARCHITECTURE, CONTRIBUTING, museum/ (lore, brand/palette, blog, screenshots incl fedorite-themed-desktop.png + fedorite-desktop-with-installer.png). Brand = real mineral (memory `fedorite-brand-identity`): palette rose #E06B8B, pearl #F1EBE9, shaft #14161C.

## ▶▶ RESUME HERE (Kannan resumes ~2026-06-25 Fri) ◀◀
LAST ACTION: Kannan installing the ISO to a virt-manager VM (ISO copied to /var/lib/libvirt/images/). Check: did Anaconda install + boot into installed Fedorite OK?
NEXT 3 STEPS (the plan, in order):
1. **SOLID** — confirm install works; make the installed VM the persistent dev workshop (iterate via dnf upgrade, no rebuilds). Finish look = theme v2: `fedorite-plymouth-theme` (boot splash) + SDDM Fedorite theme.
2. **POWERFUL** — grow the arsenal: more `fedorite-tools-*` categories (wireless, exploitation, password-attacks, forensics, RFID/SDR, post-exploitation); categorized KDE menu; harden forge with VENDORED deps (hermetic builds).
3. **TRUSTED** — ship it: ISO sha256+GPG signing; create `fedorite` COPR GROUP (URL fedorite/tools not kannan-08/); build+host the website + blog (plan in mines/museum/how-to-build-the-site.md); Secure Boot strategy; release process.
