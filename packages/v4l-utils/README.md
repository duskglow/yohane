Source: v4l-utils
Applies-To: 1.30.1-1
Kind: build-fix
Status: restored 2026-12-22 (full build with qv4l2 and qvidcap)

# v4l-utils

The video4linux libraries and tools. Yohane builds it in batch 5 for sane-backends and GStreamer, on the way to
GTK 4 (2026-12-13).

## 0001 and drop-build-deps: no Qt GUIs, no graphviz

**Problem.** v4l-utils build-depends on Qt 5 (`qtbase5-dev`, `libqt5opengl5-dev`) for two test GUIs, `qv4l2` and
`qvidcap`, and on `graphviz` for its doxygen HTML. Yohane doesn't build Qt 5 yet, and graphviz waits on GTK 4.

**Change.** `drop-build-deps` removes the three. `0001-rules-no-qt-guis.patch` turns the two GUIs off
(`-Dqv4l2=disabled -Dqvidcap=disabled`) and leaves their packages out with `-N`, the way Debian already leaves
`qvidcap` out on armel/armhf, and builds the doxygen HTML only without `nodoc`. Everything else is the same: the
libraries (`libv4l-0t64`, `libv4lconvert0t64`, `libv4l2rds0t64`, `libdvbv5-0t64`), `v4l-utils`, `dvb-tools` and
`ir-keytable`. `qv4l2` and `qvidcap` aren't in the archive.

**Version.** Patched, so `1.30.1-1+1yohane1` (decision 41), checked with `dpkg --compare-versions`.

**Restore** once Qt 5 is built: remove `drop-build-deps` and the patch, and keep the source in the `+1` series with
`keep-plus1` and `revision` 2 (decision 43).

## Restored (2026-12-22)

Removed `drop-build-deps` and `0001-rules-no-qt-guis.patch` now that Qt 5 and graphviz are in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
