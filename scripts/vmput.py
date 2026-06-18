#!/usr/bin/env python3
import sys, pexpect
HOST = "kannan@192.168.122.61"
PW = "1812"
src, dst = sys.argv[1], sys.argv[2]
child = pexpect.spawn("scp",
                      args=["-o", "StrictHostKeyChecking=no", src, f"{HOST}:{dst}"],
                      encoding="utf-8", timeout=120)
while True:
    i = child.expect(["[Pp]assword:", "yes/no", pexpect.EOF], timeout=120)
    if i == 1:
        child.sendline("yes")
    elif i == 0:
        child.sendline(PW)
    else:
        break
sys.stdout.write(child.before or "")
print("scp done")
