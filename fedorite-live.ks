# =====================================================================
# Fedorite Live  —  Phase 2 "prove the pipeline" build
# Fedora 44 · stripped KDE Plasma 6 · day-1 GREEN tools only
# Build with: livemedia-creator (see build notes)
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

# --- Day-1: Web App Hacking ---
ffuf
gobuster
# NOTE: nuclei is updates-only; livemedia-creator's %packages depsolve doesn't
# honor the updates repo here, so it is installed in %post (chroot dnf works).
%end

%post
# updates-only tools that %packages depsolve can't see (chroot dnf has metalink repos)
dnf -y install nuclei || echo "WARN: nuclei install failed" >> /root/fedorite-build-warnings.txt

# make sddm the display manager (manual symlink = what `systemctl enable sddm`
# does, but never returns non-zero in the chroot)
ln -sf /usr/lib/systemd/system/sddm.service /etc/systemd/system/display-manager.service
systemctl set-default graphical.target

# wire the live auto-config to the KDE session (creates liveuser, sddm autologin)
sed -i 's/^livesys_session=.*/livesys_session="kde"/' /etc/sysconfig/livesys
systemctl enable livesys.service livesys-late.service
%end
