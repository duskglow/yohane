Source: libproc-processtable-perl
Applies-To: 0.636-1
Kind: fix
Status: 0001 active (server tools, 2026-12-16: needrestart)

# libproc-processtable-perl

Perl's process table module, which needrestart (a default on the server image) uses.

Yohane's build stages set `nodoc`, so `dh_installexamples` installs no examples, and the shebang fix that Debian's
`debian/rules` runs right after it (`sed -i ... examples/*`) fails on the missing directory. 0001 runs that `sed`
only when the examples are there. The module and its tests are unchanged (the tests pass on libniji).

Drop 0001 if Debian guards the `sed` itself.
