Source: libvisual
Applies-To: 0.4.2-2
Kind: build-fix
Status: 0001 + drop-build-deps active (lv-tool out until SDL is built)

# libvisual

An audio visualisation library, needed by gst-plugins-base on the way to GTK 4. Yohane builds it in batch 5
(2026-12-13).

## 0001 and drop-build-deps: no lv-tool

**Problem.** libvisual build-depends on SDL 1.2 (`libsdl1.2-dev`, from sdl12-compat), only for `lv-tool-0.4`, a
stand-alone visualisation demo. Building SDL properly needs PulseAudio, PipeWire, IBus and mesa, which come later
(the desktop batch).

**Change.** `drop-build-deps` removes `libsdl1.2-dev`, and `0001-rules-no-lv-tool.patch` leaves the `lv-tool-0.4`
package out (`dh -N`). The libraries (`libvisual-0.4-0`, `libvisual-0.4-dev`) don't use SDL and are the same.

**Version.** Patched, so `0.4.2-2+1yohane1` (decision 41), checked with `dpkg --compare-versions`.

**Restore** once SDL is built: remove both, and keep the source in the `+1` series with `keep-plus1` and `revision` 2
(decision 43).
