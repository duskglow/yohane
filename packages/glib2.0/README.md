Source: glib2.0
Applies-To: 2.84.4-3~deb13u5 (excalibur)
Kind: rebuild
Status: done

# glib2.0

## Rebuild 2 (2026-12-07)

**Done once.** `rebuild` = 2, so this source's binaries are versioned `+0yohane2`. Its earlier build linked a
static library imported from Debian, libsysprof-capture-4-dev (sysprof): libglib-2.0 carries sysprof's capture code (`sysprof_clock_init`, `SYSPROF_CONTROL_FD`). That code was compiled against glibc, which Yohane's binaries
must not contain (decision 13). The import tools didn't count static archives as compiled code until 2026-12-07;
Yohane now builds that library itself, and this rebuild links Yohane's copy.
