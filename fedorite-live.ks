# =====================================================================
# Fedorite Live  —  Expedition 4: depot wired in
# Fedora 44 · stripped KDE Plasma 6 · tools from the Fedorite COPR depot
# The ISO now ships with our repo pre-wired (fedorite-release) and the
# web tool-belt (fedorite-tools-web) installed from our own forge.
# Build with: livemedia-creator (see mines/minershandbook)
# =====================================================================

# --- where packages come from (explicit baseurls: Anaconda reliably honors these
#     on a second repo line, unlike metalink/mirrorlist; fast Indian mirror) ---
url --url="https://fedora.mirror.net.in/fedora/linux/releases/44/Everything/x86_64/os/"
repo --name=updates --baseurl="https://fedora.mirror.net.in/fedora/linux/updates/44/Everything/x86_64/"

# --- installer behaviour ---
firstboot --disable
shutdown

# --- localization ---
lang en_US.UTF-8
keyboard us
timezone Asia/Kolkata --utc

# --- security / network ---
selinux --enforcing
firewall --enabled --service=mdns
rootpw --lock
services --enabled=NetworkManager --disabled=sshd
network --bootproto=dhcp --device=link --activate

# --- live graphical boot ---
xconfig --startxonboot

# --- disk image (this becomes the squashfs rootfs, not a real disk) ---
zerombr
clearpart --all --initlabel
part / --size=10240 --fstype=ext4 --label=fedorite

%packages
# core system
@core
@standard
@base-x
@hardware-support
kernel
glibc-langpack-en

# live-boot machinery
dracut-live
livesys-scripts
syslinux

# depot tooling — lets %post enable our COPR repo
dnf-plugins-core

# installer — Fedora-native Anaconda live installer ("Install to Hard Drive").
# livesys-kde already drops its launcher on the live desktop.
anaconda-live

# ISO bootloaders (BIOS + UEFI) — lorax needs these to build the boot image
grub2-pc-modules
grub2-tools
grub2-tools-extra
grub2-efi-x64
grub2-efi-x64-cdboot
shim-x64
efibootmgr

# stripped KDE Plasma 6 desktop
@kde-desktop
sddm
plasma-nm
NetworkManager-wifi
konsole
dolphin
kate

# --- Day-1: Information Gathering ---
nmap
masscan
subfinder
dnsenum
whatweb
dnsx

# NOTE: Web App Hacking tools are NOT listed here. They come from the Fedorite
# depot via the fedorite-tools-web meta-package, installed in %post — proving
# the supply chain works inside the ISO build itself.
%end

%post
# --- Wire the Fedorite depot and install the web tool-belt from our own forge ---
# (Done in %post because the chroot has full live repos + can reach our COPR,
#  unlike %packages depsolve which doesn't honor extra repos under livemedia-creator.)
dnf -y install dnf-plugins-core
dnf -y copr enable kannan-08/fedorite-tools
dnf -y install fedorite-release fedorite-tools fedorite-kde-theme \
  || echo "WARN: fedorite depot install failed" >> /root/fedorite-build-warnings.txt

# make sddm the display manager (manual symlink = what `systemctl enable sddm`
# does, but never returns non-zero in the chroot)
ln -sf /usr/lib/systemd/system/sddm.service /etc/systemd/system/display-manager.service
systemctl set-default graphical.target

# --- Fix (login): autologin the live user explicitly. livesys sets
#     Session=${DEFAULT_DESKTOP}, which can be blank and leave SDDM at the
#     greeter. A drop-in with an explicit Session overrides /etc/sddm.conf. ---
mkdir -p /etc/sddm.conf.d
cat > /etc/sddm.conf.d/99-fedorite-autologin.conf <<'AUTOLOGIN'
[Autologin]
User=liveuser
Session=plasma
Relogin=false
AUTOLOGIN

# --- Fix (UI): drop the Fedora/Plasma welcome wizard; Fedorite brands itself. ---
dnf -y remove plasma-welcome 2>/dev/null || true
for f in /etc/xdg/autostart/*welcome*.desktop; do
  [ -f "$f" ] && echo "Hidden=true" >> "$f"
done

# wire the live auto-config to the KDE session (creates liveuser, sddm autologin)
sed -i 's/^livesys_session=.*/livesys_session="kde"/' /etc/sysconfig/livesys
systemctl enable livesys.service livesys-late.service
%end
