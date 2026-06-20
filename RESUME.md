# ▶ RESUME HERE — Fedorite

**Checkpoint saved: 2026-06-20. Planned resume: ~2026-06-25 (Fri).**

A one-page pickup so we can start fast. Full detail lives in the Serena memory `fedorite-project-state` and in [`mines/`](mines/).

---

## Where we are
**Fedorite is a daily-driver-ready security OS.** The live ISO:
auto-boots "Start Fedorite" → autologins → **rose-branded KDE Plasma 6** → full **`fedorite-tools`** belt (web + recon) from our **signed COPR depot** → **"Install to Hard Drive"** (Anaconda) for a persistent install.

Everything is committed + pushed to `github.com/krisk248/fedorite` (private). The COPR depot is public: `kannan-08/fedorite-tools`.

## Last action (verify on resume)
Kannan was **installing the ISO into a virt-manager VM** (ISO copied to `/var/lib/libvirt/images/`). 
**→ First thing on resume: did the install finish and boot into installed Fedorite?** If anything broke in Anaconda or first boot, paste the error.

## The ISO
`Fedorite-Live-KDE-44-x86_64.iso` (~2.9 GB) — on the build VM at `~/Fedorite-Live-KDE-44-x86_64.iso` (rebuildable any time; not in git).

## The build VM
`kannan@192.168.122.61` (pw `1812`) — has all build + packaging tools, COPR token, repo enabled.

---

## The next 3 steps (the plan)

### 1. SOLID — persistent workshop + finish the look
- Confirm the install works; make the installed VM the **dev workshop** (iterate via `dnf upgrade`, no rebuilds).
- **Theme v2:** `fedorite-plymouth-theme` (boot splash) + a Fedorite **SDDM** login theme — packaged, like `fedorite-kde-theme`.

### 2. POWERFUL — grow the arsenal
- More `fedorite-tools-*` categories: **wireless, exploitation, password-attacks, forensics, RFID/SDR, post-exploitation**.
- A categorized KDE tool **menu**.
- Harden the forge: **vendor** Rust/Go deps for hermetic builds.

### 3. TRUSTED — ship it to the world
- ISO **sha256 + GPG signing**.
- Create a **`fedorite` COPR group** (URL `fedorite/tools`, not `kannan-08/`).
- Build + host the **website + blog** (plan in `mines/museum/how-to-build-the-site.md`).
- **Secure Boot** strategy; a real release process.

---

## How to build + verify (cheat sheet)
1. Edit `packaging/fedorite-live.ks`.
2. On VM `.61`: `setenforce 0`; `rm -rf ~/fedorite/result`; run `livemedia-creator ... --resultdir ~/fedorite/result` (~15-20 min).
3. `bash scripts/fix-iso-boot.sh ~/fedorite/result/boot.iso /home/kannan/Fedorite-Live-KDE-44-x86_64.iso`.
4. Pull to host, `python3 scripts/bootshot.py <iso> /tmp/shots [--grub-pick] [--sddm-login] 60 110 160` → review the PNGs.

Add a tool: write `.spec` → `copr-cli build fedorite-tools <srpm>` → add `Requires:` to a meta + bump it → users get it on `dnf upgrade`.
