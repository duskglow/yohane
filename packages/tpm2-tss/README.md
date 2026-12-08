Source: tpm2-tss
Applies-To: 4.1.3-1.2
Kind: build-fix
Status: active

# tpm2-tss

## 0001: the FAPI tmpfiles.d snippet without systemd-tmpfiles (2026-11-24)

**Problem.** `configure` installs `tpm2-tss-fapi.conf` (tmpfiles.d) only when it finds `systemd-tmpfiles` on the build
host. A Devuan build root has none, but `debian/libtss2-fapi1t64.install` always names the file, so `dh_install`
failed on missing files.

**Change.** `patches/0001-tmpfiles-snippet-without-systemd.patch` passes `ac_cv_prog_systemd_tmpfiles=yes`, so the
snippet is built and shipped as in Debian (tmpfiles.d is read by any tmpfiles implementation, not only systemd's).
With DESTDIR set, the install hook creates the FAPI directories itself, so the build never runs the tool.

## Rebuild 2 (2026-12-07)

**Done once.** `rebuild` = 2, so this source's binaries are versioned `+0yohane2`. Its earlier build linked a
static library imported from Debian, uthash-dev (uthash): tpm2-tss links uthash's libut.a. That code was compiled against glibc, which Yohane's binaries
must not contain (decision 13). The import tools didn't count static archives as compiled code until 2026-12-07;
Yohane now builds that library itself, and this rebuild links Yohane's copy.
