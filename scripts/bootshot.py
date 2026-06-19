#!/usr/bin/env python3
"""Boot a live ISO headless under QEMU/KVM, optionally drive the GRUB menu,
and auto-capture screenshots at given times (seconds).
Usage: bootshot.py <iso> <outdir> [--grub-pick] [t1 t2 t3 ...]"""
import socket, json, time, subprocess, sys, os

args = sys.argv[1:]
iso = args.pop(0)
outdir = args.pop(0)
grub_pick = "--grub-pick" in args
sddm_login = "--sddm-login" in args
args = [a for a in args if not a.startswith("--")]
times = [int(x) for x in args] or [60, 110, 160]
os.makedirs(outdir, exist_ok=True)
qmp_path = "/tmp/fed-qmp.sock"
if os.path.exists(qmp_path):
    os.remove(qmp_path)

qemu = subprocess.Popen([
    "qemu-system-x86_64", "-enable-kvm", "-cpu", "host",
    "-m", "4096", "-smp", "2",
    "-cdrom", iso, "-boot", "d",
    "-display", "none", "-vga", "std",
    "-qmp", "unix:%s,server,nowait" % qmp_path,
    "-netdev", "user,id=n0", "-device", "virtio-net,netdev=n0",
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

s = socket.socket(socket.AF_UNIX)
for _ in range(100):
    try:
        s.connect(qmp_path); break
    except OSError:
        time.sleep(0.2)
s.recv(65536)
def hmc(line):
    s.sendall((json.dumps({"execute": "human-monitor-command",
              "arguments": {"command-line": line}}) + "\n").encode())
    time.sleep(0.4); return s.recv(65536)
s.sendall(b'{"execute":"qmp_capabilities"}\n'); time.sleep(0.3); s.recv(65536)

start = time.time()
def wait_until(t):
    d = t - (time.time() - start)
    if d > 0: time.sleep(d)

if grub_pick:
    wait_until(9)          # GRUB menu is up by now
    hmc("sendkey up")      # move from "Test media" (default) to "Start Fedorite"
    time.sleep(0.4)
    hmc("sendkey ret")     # boot it

if sddm_login:
    wait_until(125)        # SDDM greeter should be up; liveuser has no password
    hmc("sendkey ret")     # log in the selected live user
    time.sleep(1)
    hmc("sendkey ret")

shots = []
for t in times:
    wait_until(t)
    ppm = os.path.join(outdir, "boot_%03d.ppm" % t)
    hmc("screendump %s" % ppm); time.sleep(1)
    if os.path.exists(ppm):
        png = ppm[:-4] + ".png"
        subprocess.run(["magick", ppm, png], check=False); os.remove(ppm)
        shots.append(png); print("captured t=%ds -> %s" % (t, png), flush=True)

qemu.terminate()
try: qemu.wait(timeout=10)
except subprocess.TimeoutExpired: qemu.kill()
print("DONE shots:", " ".join(shots))
