Source: pinentry
Applies-To: excalibur
Kind: bootstrap
Status: partly restored 2026-12-17 (GTK 2, GNOME 3 and curses back; Qt, KDE and FLTK out)

# pinentry

## T2 trim (2026-11-24): the GUI pinentries (GTK 2, GNOME/gcr, Qt 6, FLTK, KDE)

**Bootstrap only (decisions 16 and 24).** Yohane builds pinentry without the GUI pinentries (GTK 2, GNOME/gcr, Qt 6, FLTK, KDE), because they pull in Qt 6, GTK, the KDE frameworks and libsecret. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** the build profile `pkg.pinentry.onlytty`, which Debian's packaging defines, in `build-profiles`.

**Restore** in the full pass, or when a package Yohane ships needs it: remove `pkg.pinentry.onlytty` from `build-profiles`.

## Partly restored (2026-12-17): the GTK and curses pinentries

`build-profiles` (`pkg.pinentry.onlytty`) is removed, so pinentry-curses (which `onlytty` had switched off too, leaving
only pinentry-tty), pinentry-gtk2 and pinentry-gnome3 (gcr, libsecret) are built again. Debian's profile can only turn
every GUI on or off together, so `patches/0001-no-qt-no-fltk.patch` configures the Qt and FLTK pinentries off and
removes their packages, and `drop-build-deps` drops `qt6-base-dev`, the two KDE frameworks and `libfltk1.3-dev`.
The version is `1.3.1-2+1yohane1` (decision 41), above the `+0yohane1` bootstrap build.

**Restore the rest** once Qt 6, the KDE frameworks and FLTK are built: remove the patch and `drop-build-deps`.

## Fully restored (2026-12-24): pinentry-qt and pinentry-fltk back

With Qt 6, KDE Frameworks 6 (`kf6-kguiaddons`, `kf6-kwindowsystem`), and FLTK 1.3 built,
`drop-build-deps` and `0001-no-qt-no-fltk.patch` are removed. `keep-plus1` and `revision` 2
keep the package in the `+1` series (`1.3.1-2+1yohane2`, decision 43) with `indep-root: stage4`.
