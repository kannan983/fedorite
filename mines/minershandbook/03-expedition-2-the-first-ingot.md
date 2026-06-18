# 03 · Expedition 2 — The First Ingot (Building the ISO)

> *The first time you pour molten metal into a mould, it cracks. Then it cracks again. This expedition is the honest story of seven cracks — and the bootable ISO that came out the other side.*

---

## 🧠 Mental model for this expedition

A distro **build is a pipeline**, and every stage can *veto* the run:

```
depsolve → download → install → %post → squashfs → initramfs → boot-image → ISO
```

You don't debug "the build." You read **which stage said no**, fix that one input, and re-run. The log always names the guilty stage. That's the entire craft of image-building.

> **🔗 Analogy:** It's flat-pack furniture. Every failure is "this panel doesn't belong here" or "you're missing bracket #4." The instructions normally hide these screws; we placed every screw by hand, which is *why* we now understand the whole thing.

---

## The GROW for Expedition 2

- **G — Goal:** Produce one real, bootable Fedorite live ISO (stripped KDE + day-1 tools).
- **R — Result:** `Fedorite-Live-KDE-44-x86_64.iso`, 2.8 GB, boots to a KDE desktop with tools.
- **O — Objective:** The build tooling is mature; the friction was in details (see the seven cracks). Some planned tools turned out not to exist in Fedora.
- **W — Writing:** Achieved. Pipeline proven end-to-end; ISO booted and tools run.

---

## The setup (the assay office)

We never build on the Architect's real machine — a failed `--no-virt` build "may trash the host." So we built inside a **disposable Fedora 44 VM** (the *assay office*). Rule learned in Model #1: the builder should be the **same Fedora release** as the thing being built. Host F44 → VM F44 → ISO F44, all aligned.

Build deps installed in the VM:
```bash
sudo dnf install lorax anaconda-tui   # livemedia-creator + the installer it drives
sudo setenforce 0                      # SELinux must be Permissive while building
```

---

## The blueprint (Kickstart) — the shape

The whole ISO is described by one text file, `fedorite-live.ks`. Its skeleton:

```kickstart
url --url="<a fast Fedora mirror>/releases/44/Everything/x86_64/os/"
repo --name=updates --baseurl="<same mirror>/updates/44/Everything/x86_64/"

firstboot --disable
shutdown
lang en_US.UTF-8 ; keyboard us ; timezone Asia/Kolkata --utc
selinux --enforcing
services --enabled=NetworkManager --disabled=sshd
part / --size=10240 --fstype=ext4 --label=fedorite

%packages
@core
@base-x
@kde-desktop          # stripped KDE Plasma 6
sddm konsole dolphin kate plasma-nm
# boot machinery + bootloaders (see Crack #7)
dracut-live livesys-scripts syslinux
grub2-pc-modules grub2-efi-x64 grub2-efi-x64-cdboot shim-x64 efibootmgr
# day-1 tools (green ore)
nmap masscan subfinder dnsenum whatweb dnsx ffuf gobuster
%end

%post
dnf -y install nuclei     # red/updates-only tool — installed at finishing-time
ln -sf /usr/lib/systemd/system/sddm.service /etc/systemd/system/display-manager.service
systemctl set-default graphical.target
sed -i 's/^livesys_session=.*/livesys_session="kde"/' /etc/sysconfig/livesys
systemctl enable livesys.service livesys-late.service
%end
```

Then we build with:
```bash
sudo livemedia-creator --ks fedorite-live.ks --no-virt --make-iso --iso-only \
  --project Fedorite --releasever 44 --volid Fedorite-44 \
  --resultdir ~/fedorite/result --tmp /var/tmp
```

---

## 🪨 The seven cracks (and the fix for each)

This is the real education. Each crack is a true Fedora-build lesson.

| # | The crack | Why it happened | The fix |
|---|---|---|---|
| 1 | `spin-kickstarts` won't install | Retired in Fedora 44 — the old `%include` files are gone | Write a **self-contained** Kickstart (cleaner anyway) |
| 2 | `text` directive rejected | `livemedia-creator` sets the display mode itself | Delete the `text` line |
| 3 | `naabu`, `assetfinder`, `wfuzz` "No match" | They're **not actually in Fedora 44** (optimistic research) | Dropped them — caught by a *dry-run* before a real build |
| 4 | `nuclei` "No match" at build-time | `nuclei` is *updates-only*, and the build's prep kitchen can't see the updates shelf | Install `nuclei` in **`%post`** (Mental Model #3 in action) |
| 5 | `sddm` enable was fatal | `services --enabled=sddm` treats any non-zero exit as fatal | Create the `display-manager.service` symlink in `%post` instead |
| 6 | Orphan processes / stuck mounts | Killed builds left `anaconda` + loop-mounts behind | **Reboot the VM** for a guaranteed clean slate |
| 7 | ISO boot-image build failed | Missing `/usr/lib/grub/i386-pc` (BIOS boot modules) | Add the bootloader packages (`grub2-pc-modules`, …) to `%packages` |

> **🔗 Analogy for Crack #4:** the prep kitchen (build-time) works from this morning's delivery and had never heard of `nuclei`. The finished restaurant kitchen (`%post`) can phone the supplier directly — so we ordered it there.

---

## The payoff

After the seventh fix, the build reached `EXIT_0` and produced **`Fedorite-Live-KDE-44-x86_64.iso`** (2.8 GB, hybrid BIOS+UEFI bootable). Booted in a VM, it came up to **KDE Plasma 6**, auto-logged in as `liveuser`, and the tools ran (`ffuf`, `nmap`, `nuclei`, …).

**Confirmed day-1 tools (all 🟢 green except nuclei):** `nmap`, `masscan`, `subfinder`, `dnsenum`, `whatweb`, `dnsx`, `ffuf`, `gobuster`, + `nuclei` (via `%post`).

---

## The lesson from Expedition 2

> **A build fails one stage at a time, and the log always names the stage.** The skill isn't avoiding failures — it's reading them calmly and fixing one input at a time. Also: **dry-run your package list before a 20-minute build** (it saved us from cracks that would've cost an hour each).

Next, the big one — turning red ore into a real, public supply chain: [`04-expedition-3-the-copper-forge.md`](04-expedition-3-the-copper-forge.md).
