# Fedorite — Dev Workflow + Boot/Login/UI Fixes (2026-06-19)

## Fast feedback workflow (how to see changes without manual boot)
1. **Desktop/theme/login-look/config/tools** → make them depot PACKAGES, `dnf upgrade` in a persistent dev VM → see live. No ISO rebuild.
2. **Boot/SDDM/installer visuals** → `scripts/bootshot.py` = headless QEMU+KVM auto-screenshot harness (HOST has KVM/magick). 
3. **Full ISO rebuild** → only for final validation (~15-20 min).
Unifier: OS look/branding as packages (`fedorite-kde-theme`, `fedorite-config`).

## scripts/bootshot.py
`python3 scripts/bootshot.py <iso> <outdir> [--grub-pick] [--sddm-login] t1 t2...`
Boots ISO headless (qemu -enable-kvm -m4096 -cdrom, -display none, QMP socket), optional GRUB pick (sendkey up+ret) + SDDM login (sendkey ret, liveuser passwordless), screendump→PPM→PNG via magick. Captures at given seconds.

## scripts/fix-iso-boot.sh
Post-processes a built live ISO so default boot = "Start Fedorite" (entry 0) not "Test this media" (entry 1). Uses `xorriso -boot_image any replay -map` to edit /EFI/BOOT/grub.cfg AND /boot/grub2/grub.cfg (`set default="1"`→`"0"`) while keeping BIOS+UEFI bootable. **Write output to a kannan-owned disk path (/home/kannan/...), NOT /tmp (tmpfs 4.9G) or result/ (root-owned)** — else "Image write cancelled"/libburn FAILURE.

## The 3 findings — ALL FIXED + verified unassisted by bootshot
1. **BOOT** ✅ — was: GRUB default="1" = "Test this media" → checkisomd5 fails → halt. Fix: fix-iso-boot.sh sets default="0". Now auto-boots Start Fedorite.
2. **LOGIN** ✅ — was: SDDM greeter idle (livesys-kde sets Session=${DEFAULT_DESKTOP}, blank). Fix: kickstart %post writes /etc/sddm.conf.d/99-fedorite-autologin.conf (User=liveuser Session=plasma Relogin=false). Now autologins to KDE.
3. **UI** ✅ — was: "Welcome to Fedora Linux" popup. Fix: %post `dnf -y remove plasma-welcome` + Hidden=true on /etc/xdg/autostart/*welcome*. Now clean desktop.
Verified: `bootshot.py <iso> out 60 110 160` (no flags) → auto-boot → autologin → KDE Plasma 6 desktop, no welcome. Screenshot confirmed.

## Build pipeline now
1. edit kickstart (packaging/fedorite-live.ks; %post wires depot + autologin + welcome removal). 2. `livemedia-creator --no-virt --make-iso ... --resultdir ~/fedorite/result` on VM (.61, setenforce 0 first, resultdir must not pre-exist). 3. `bash fix-iso-boot.sh result/boot.iso /home/kannan/Fedorite-Live-KDE-44-x86_64.iso`. 4. pull to host, `bootshot.py` verify.

## Still TODO
- Full visual rebrand (rose wallpaper+accent, Plymouth, SDDM theme) as `fedorite-kde-theme` depot package (palette in mines/museum/brand-and-palette.md).
- Calamares installer in ISO for persistent install.
- Persistent dev VM; 3-month daily-driver test.
- Harden forge: vendor Rust/Go deps (currently using COPR --enable-net on).
