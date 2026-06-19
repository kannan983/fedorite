#!/bin/bash
# Post-process a Fedorite live ISO so the DEFAULT boot entry is
# "Start Fedorite" instead of "Test this media & start Fedorite"
# (which runs a media check that adds delay / can halt headless boots).
# Keeps the ISO bootable on BIOS + UEFI via xorriso "-boot_image any replay".
#
# Usage: fix-iso-boot.sh <input.iso> <output.iso>
set -euo pipefail
IN="$1"; OUT="$2"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# Pull the two boot menus out of the ISO
xorriso -osirrox on -indev "$IN" -extract /EFI/BOOT/grub.cfg   "$WORK/efi-grub.cfg"
xorriso -osirrox on -indev "$IN" -extract /boot/grub2/grub.cfg "$WORK/bios-grub.cfg"

# Entry 0 = "Start Fedorite", entry 1 = "Test this media". Make 0 the default.
sed -i 's/^set default="1"/set default="0"/' "$WORK/efi-grub.cfg" "$WORK/bios-grub.cfg"

# Repack, replaying the existing El Torito / isohybrid boot setup so it stays bootable
xorriso -indev "$IN" -outdev "$OUT" \
  -boot_image any replay \
  -map "$WORK/efi-grub.cfg"  /EFI/BOOT/grub.cfg \
  -map "$WORK/bios-grub.cfg" /boot/grub2/grub.cfg

echo "fixed ISO written: $OUT"
