Source: sysstat
Applies-To: 12.7.5-2
Kind: fix
Status: 0001 active (server tools, 2026-12-16)

# sysstat

`sar`, `iostat` and friends, defaults on the server image (owner 2026-12-16).

Yohane's build stages set `nodoc`, so `dh_installexamples` installs no examples, and the rename Debian's
`debian/rules` runs right after it (`cd .../examples && mv README.md README.irqstat`) fails on the missing directory.
0001 runs it only when the examples are there. The programs are unchanged.

Its Architecture: all package `isag` comes from the indep stage, since the source is patched.
