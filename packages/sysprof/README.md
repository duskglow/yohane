Source: sysprof
Applies-To: 48.0-2 (excalibur)
Kind: dependency trim (decision 24)
Status: active

# sysprof

Built by Yohane from 2026-12-07 for `libsysprof-capture-4-dev`, a static library (`libsysprof-capture-4.a`) that
glib links into itself. Until then that package was imported from Debian, because the import tools didn't count
static archives as compiled code (fixed in tools/builddeps and tools/mkimported); glibc-built code doesn't belong in
Yohane binaries (decision 13).

## Without the GUI (2026-12-07)

**Permanent while Yohane has no desktop.** Yohane builds sysprof with Debian's own build profile
`pkg.sysprof.nogui`, so there is no `sysprof` GUI package. The libraries (`libsysprof-6-6`, `libsysprof-6-dev`,
`libsysprof-6-modules`, `libsysprof-capture-4-dev`) are unchanged.

**Why:** the GUI needs GTK 4, libadwaita and libpanel, and through them about 500 sources Yohane hasn't built
(GStreamer, PulseAudio, webkit, Qt, mesa, ...), all for a desktop profiler.

**How:** `build-profiles` lists the profile.

**Restore** when desktops come (decision 39): drop `build-profiles`.
