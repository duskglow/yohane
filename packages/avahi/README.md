Source: avahi
Applies-To: excalibur
Kind: bootstrap
Status: restored 2026-12-17 (full build)

# avahi

## T2 trim (2026-11-24): avahi-discover and the GTK/Qt UI libraries

**Bootstrap only (decisions 16 and 24).** Yohane builds avahi without avahi-discover and the GTK/Qt UI libraries, because they pull in GTK 3. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** the build profile `pkg.avahi.nogui`, which Debian's packaging defines, in `build-profiles`.

**Restore** in the full pass, or when a package Yohane ships needs it: remove `pkg.avahi.nogui` from `build-profiles`.

## Restored (2026-12-17)

`build-profiles` (`pkg.avahi.nogui`) is removed and the package builds as in Debian. avahi's GTK 3 tools are back: `avahi-discover`, `bssh`/`bvnc` (`avahi-ui-utils`) and `libavahi-ui-gtk3-0`. GTK 3 is built. It's a same-version rebuild:
`rebuild` 2 gives `+0yohane2`, which sorts above the `+0yohane1` bootstrap build (checked with `dpkg --compare-versions`).
