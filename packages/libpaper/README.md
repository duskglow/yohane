Source: libpaper
Applies-To: 2.2.5-0.3 (excalibur)
Kind: rebuild
Status: done

# libpaper

## Rebuild 2 (2026-12-07)

**Done once.** `rebuild` = 2, so this source's binaries are versioned `+0yohane2`. Its earlier build linked a
static library imported from Debian, libiberty-dev (libiberty): libpaper links libiberty.a. That code was compiled against glibc, which Yohane's binaries
must not contain (decision 13). The import tools didn't count static archives as compiled code until 2026-12-07;
Yohane now builds that library itself, and this rebuild links Yohane's copy.
