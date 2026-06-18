#!/usr/bin/env python3
import sys, pexpect

HOST = "kannan@192.168.122.61"
PW = "1812"

cmd = sys.argv[1]
child = pexpect.spawn("ssh",
                      args=["-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=15", HOST, cmd],
                      encoding="utf-8", timeout=900)
while True:
    i = child.expect(["[Pp]assword:", "yes/no", pexpect.EOF], timeout=900)
    if i == 1:
        child.sendline("yes")
    elif i == 0:
        child.sendline(PW)
    else:
        break
sys.stdout.write(child.before or "")
