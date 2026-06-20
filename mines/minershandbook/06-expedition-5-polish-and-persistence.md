# 06 · Expedition 5 — Polish & Persistence (Making It a Real OS)

> *A bootable ISO with tools is a proof. A system that boots clean, looks like itself, installs to disk, and shows you your changes in seconds — that's an operating system people use. This expedition crossed that line.*

---

## 🧠 Mental model for this expedition

The earlier expeditions built the *machine*. This one made it **feel like a product**, by matching each kind of change to the right **feedback speed** instead of rebuilding the whole ISO every time:

```
desktop / theme / config / tools  →  a PACKAGE → dnf upgrade in a live VM   (seconds)
boot splash / login / "does it boot" →  auto-screenshot harness               (~3 min)
final assembled kit                →  full ISO rebuild                         (~15-20 min)
```

> **🔗 Analogy:** you don't demolish a house to test wallpaper. You hang a sample and look. Most "OS changes" are wallpaper — make them packages, look via `dnf upgrade`; only re-pour the foundation (the ISO) when validating the whole build.

---

## The GROW for Expedition 5

- **G — Goal:** Turn the working ISO into a clean, branded, installable, fast-to-iterate OS.
- **R — Result:** Auto-boots cleanly, autologins, rose-branded desktop, full tool belt, "Install to Hard Drive."
- **O — Objective:** Most polish belongs in packages; only a few things truly need a fresh boot.
- **W — Writing:** Done — Fedorite is daily-driver-ready; every fix was verified automatically.

---

## Part 1 — The auto-screenshot harness (`scripts/bootshot.py`)

The biggest workflow win. It boots the ISO **headless under QEMU/KVM on the host** and captures screenshots at timed marks — so boot/login/UI changes are verified by *looking at a PNG*, not by manually booting.

```bash
python3 scripts/bootshot.py <iso> <outdir> [--grub-pick] [--sddm-login] 60 110 160
```
It can even drive the GRUB menu and the login screen (sending keys via QEMU's monitor). On its very first run it caught **three real bugs** with zero manual effort.

> **🔗 Analogy:** instead of standing in the doorway every time to check the lights, you installed a camera that snaps a photo on demand.

---

## Part 2 — The three findings, and their fixes

The harness surfaced three issues — each mapping to a roadmap category (boot, login, UI):

| # | Finding | Root cause | Fix |
|---|---|---|---|
| **Boot** | Default GRUB entry was "Test this media" → media check **halted** the boot | `set default="1"` in the ISO's grub.cfg | `scripts/fix-iso-boot.sh` post-processes the ISO (xorriso) to `default="0"` = "Start Fedorite" |
| **Login** | SDDM sat at the greeter, no autologin | livesys set `Session=` blank | `%post` writes `/etc/sddm.conf.d/99-fedorite-autologin.conf` with an explicit `Session=plasma` |
| **UI** | "Welcome to Fedora Linux" popup | the `plasma-welcome` wizard | `%post` removes `plasma-welcome` + hides any welcome autostart |

All three were re-verified by the harness **unassisted** (no `--grub-pick`, no `--sddm-login`): auto-boot → autologin → clean desktop.

> **🪨 Boot-fix lesson:** editing a file inside a hybrid (BIOS+UEFI) ISO and keeping it bootable needs `xorriso -boot_image any replay -map`. And write the output to a real disk path you own — `/tmp` is a small tmpfs, and the build's `result/` is root-owned.

---

## Part 3 — `fedorite-kde-theme` (UI as a package)

The desktop was still Fedora-blue. We fixed that **the right way — as a depot package**, so it flows via `dnf` and applies to live *and* installed systems:

- a generated **wallpaper** (dark shaft + rose faceted gem, "FEDORITE — find the hidden structure"), shipped to `/usr/share/wallpapers/Fedorite/`
- a **Fedorite color scheme** + the **rose accent** (`#E06B8B`)
- a **first-run applier** (`/usr/libexec/fedorite/apply-theme` + an autostart) that sets the look once per user, leaving them free to change it

Every file lives in a Fedorite-owned path → **no conflicts** with Fedora's KDE defaults. Built on COPR, installed by the ISO's `%post`, and confirmed by the harness: the **rose desktop** replaced Fedora-blue.

> This is the template for *all* future look changes (Plymouth, SDDM): art → package → COPR → installed via dnf → verified by a screenshot.

---

## Part 4 — Persistent install (Anaconda)

A live ISO you can only screenshot isn't a daily driver. We added an **installer** so Fedorite goes to disk.

We chose **Anaconda** over Calamares — an honest, no-bias call: Calamares *is* in Fedora 44, but it needs a fragile custom config and is hard to auto-verify, while **Anaconda is Fedora-native, rock-solid, and already half-wired** (livesys puts its "Install to Hard Drive" launcher on the desktop). One line — `anaconda-live` in `%packages` — and the launcher appeared, verified on the rose desktop.

> **🔗 Analogy:** for the door people walk through to live in the house, you fit the sturdy, proven lock — not the prettier one that sometimes sticks.

---

## The lessons from Expedition 5

> 1. **Match feedback speed to the change** — packages + a live VM for most things; an auto-screenshot for boot visuals; full rebuilds rarely.
> 2. **Make the OS itself into packages** — theme, branding, config — so `dnf` carries them and you iterate in seconds.
> 3. **Verify by looking** — the harness turned "boot it and check" into an automated screenshot, and it found bugs a human glance would miss.
> 4. **Pick boring reliability where it counts** — the installer is not the place to be clever.

**Where Fedorite stands:** auto-boots → autologins → rose-branded KDE → full signed tool belt → installs to disk. A real operating system.

Next: the persistent dev workshop, the full arsenal, and shipping it to the world (see the roadmap in [`../README.md`](../README.md) and the Serena state memory).
