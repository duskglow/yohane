Source: libxfce4ui
Applies-To: 4.20.1-1
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (Glade catalog out)

# libxfce4ui

The Glade catalog (`libxfce4ui-glade`, which lets the Glade interface designer use the Xfce widgets) is left out:
Glade needs WebKitGTK and GJS, which Yohane doesn't build. `0001-rules-no-glade.patch` configures with
`--disable-gladeui2` and leaves the package out with `dh -N`; `drop-build-deps` drops `libgladeui-dev`. The
library and its tools are unchanged. Version `+1yohane1`.
