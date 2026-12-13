Source: lightdm
Applies-To: 1.32.0-6+deb13u1
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (Qt 5 binding out until Qt 5 is built)

# lightdm

Yohane doesn't build Qt 5 yet, so the Qt binding of the greeter library is turned off:
`0001-rules-no-qt5-binding.patch` configures with `--disable-liblightdm-qt5` and leaves out its two packages
(`liblightdm-qt5-3-0`, `liblightdm-qt5-3-dev`) with `dh -N`; `drop-build-deps` drops `qtbase5-dev`. The GObject
library, which the GTK greeter uses, and lightdm itself are unchanged. Version `+1yohane1`.
