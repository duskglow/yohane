Source: wpa
Applies-To: excalibur
Kind: build-profile
Status: active

# wpa

## Without the Qt GUI (2026-12-17)

Yohane builds wpa with Debian's own `pkg.wpa.nogui` profile (in `build-profiles`), which leaves out `wpa_gui`, the
optional Qt 5 front end. Qt 5 isn't built yet. `wpasupplicant` itself, which NetworkManager uses to join Wi-Fi
networks, is built as in Debian. It's part of the task-xfce-desktop gap (owner 2026-12-17: "packages first").

**Restore** once Qt 5 is in the archive: remove `build-profiles` and rebuild (`wpagui` comes back).
