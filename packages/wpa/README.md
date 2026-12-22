Source: wpa
Applies-To: excalibur
Kind: build-profile + build-fix
Status: restored 2026-12-22 (wpagui back; nodoc build fix kept)

# wpa

## Without the Qt GUI (2026-12-17)

Yohane builds wpa with Debian's own `pkg.wpa.nogui` profile (in `build-profiles`), which leaves out `wpa_gui`, the
optional Qt 5 front end. Qt 5 isn't built yet. `wpasupplicant` itself, which NetworkManager uses to join Wi-Fi
networks, is built as in Debian. It's part of the task-xfce-desktop gap (owner 2026-12-17: "packages first").

**Restore** once Qt 5 is in the archive: remove `build-profiles` and rebuild (`wpagui` comes back).

## Build fix: nodoc (2026-12-17)

Yohane builds with the `nodoc` profile. Then `dh_installexamples` installs no example C files, and debian/rules'
`execute_after_dh_installexamples`, which rewrites their includes with `sed -i`, fails because it finds no file.
`patches/0001-honour-nodoc-examples.patch` skips that step under nodoc, as Yohane's cracklib2 patch does for its
manuals. The version becomes `2:2.10-24+deb13u2+1yohane1` (decision 41). Worth keeping even after the GUI comes back.

## Restored (2026-12-22)

Removed `pkg.wpa.nogui` from `build-profiles` now that Qt 5 is in the archive, restoring `wpagui`; kept `0001-honour-nodoc-examples.patch` and bumped `revision` to 2.
