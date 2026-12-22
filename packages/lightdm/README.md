Source: lightdm
Applies-To: 1.32.0-6+deb13u1
Kind: dependency trim (decision 24)
Status: restored 2026-12-22 (full build with Qt 5 greeter binding)

# lightdm

Yohane doesn't build Qt 5 yet, so the Qt binding of the greeter library is turned off:
`0001-rules-no-qt5-binding.patch` configures with `--disable-liblightdm-qt5` and leaves out its two packages
(`liblightdm-qt5-3-0`, `liblightdm-qt5-3-dev`) with `dh -N`; `drop-build-deps` drops `qtbase5-dev`. The GObject
library, which the GTK greeter uses, and lightdm itself are unchanged. Version `+1yohane1`.

## Restored (2026-12-22)

Removed `drop-build-deps` and `0001-rules-no-qt5-binding.patch` now that Qt 5 is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
