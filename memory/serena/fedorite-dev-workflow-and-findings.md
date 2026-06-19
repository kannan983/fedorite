# Fedorite — Dev Workflow + Boot Findings (2026-06-19)

## Fast feedback workflow (decided, answering "how to see changes without manual boot each time")
Three speeds, match tool to change type:
1. **Desktop/theme/login-look/config/tools** → make them PACKAGES in the COPR depot, install once in a persistent dev VM, then `dnf upgrade` + relogin to see live (seconds–minutes). No ISO rebuild.
2. **Boot splash / SDDM / installer / "does it boot"** → **automated QEMU+KVM boot-screenshot harness** at `scripts/bootshot.py` (runs on HOST, which has KVM). Captures PNGs at timed marks; Claude reviews them. No manual booting.
3. **Full ISO rebuild** → only for final validation (~20 min).
Unifier: turn the OS look/branding into packages (`fedorite-kde-theme`, `fedorite-plymouth-theme`, `fedorite-config`) so UI+branding flow through `dnf` like tools. Persistent install needs an installer (Calamares recommended, or Anaconda) added to the live ISO.

## scripts/bootshot.py (the harness)
Usage: `python3 scripts/bootshot.py <iso> <outdir> [--grub-pick] [--sddm-login] t1 t2...`
Boots ISO headless (qemu-system-x86_64 -enable-kvm -m 4096 -cdrom, -display none, QMP unix socket), optionally drives GRUB (sendkey up+ret to pick "Start Fedorite") and SDDM (sendkey ret to login passwordless liveuser), screendumps to PPM at each time, converts to PNG via `magick`. Host has qemu/kvm/magick/ffmpeg, user in kvm+libvirt groups.

## THREE boot/login/UI issues found by the harness (to fix — map to Kannan's roadmap)
1. **BOOT:** GRUB default entry is "Test this media & start Fedorite 44" (runs checkisomd5 → media check FAILED → halt). Should default to "Start Fedorite 44". Fix: change default boot entry / skip media check (lorax bootloader config; may need post-process of grub.cfg+isolinux.cfg or a bootloader --append / custom template).
2. **LOGIN:** SDDM shows the greeter and sits idle — live session does NOT autologin liveuser. livesys-kde autologin not taking effect. Need to configure SDDM autologin ([Autologin] User=liveuser Session=plasma in /etc/sddm.conf.d/) — investigate why livesys didn't. (liveuser has no password, so Enter at greeter logs in.)
3. **UI/branding:** desktop shows "Welcome to Fedora Linux!" Welcome Center — replace/disable + Fedorite branding (wallpaper, palette from museum/brand-and-palette.md).
Core OS is HEALTHY: boots to KDE Plasma 6 (panel/tray/wallpaper fine); tools (fedorite-tools web+recon, dalfox, sqlmap) confirmed installed from COPR in %post.

## This turn's deliverables (Exp 4 cont.)
- Built `fedorite-tools-recon` (nmap masscan subfinder dnsenum dnsx whatweb) + `fedorite-tools` ("everything" = web+recon) metas → COPR (succeeded).
- Kickstart %post now installs `fedorite-tools` (full belt) from depot.
- Rebuilt depot-wired full-belt ISO (EXIT_0); %post pulled fedorite-tools/web 1.1/recon/dalfox/sqlmap from COPR (GPG-verified). ISO on host at `Fedorite-Live-KDE-44-x86_64.iso`.
- Auto-screenshot harness built + demonstrated.

## Next
Fix the 3 findings (boot default, autologin, branding) — ideally as packages/config so they flow via dnf; add Calamares installer for persistent install; set up persistent dev VM. Then 3-month daily-driver test.
