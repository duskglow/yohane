Source: pipewire
Applies-To: 1.4.2-1
Kind: dependency trim
Status: active

# pipewire

## Without FFADO, libcamera and LDAC (2026-12-17)

Media batch trims (decision 24: heavy optional features off). The libraries they need pull in large chains Yohane
doesn't build yet:

- **FFADO** (FireWire audio interfaces, `-Dlibffado`);
- **libcamera** (the `libspa-0.2-libcamera` plugin, for cameras that need libcamera's pipeline handlers; ordinary
  webcams still work through V4L2);
- **LDAC** (Sony's Bluetooth codec, whose library needs Android's build tools). The other Bluetooth codecs (SBC, AAC is
  off in Debian too, aptX, LC3, Opus) stay.

`patches/0001-no-ffado-libcamera-ldac.patch` sets `LIBFFADO`, `LIBCAMERA` and `BLUEZ5_CODEC_LDAC` to `disabled` in
debian/rules and drops the `libspa-0.2-libcamera` package. `drop-build-deps` removes their build dependencies and
`libsnapd-glib-dev`, which Debian's rules only use on Ubuntu (`SNAP` is already `disabled` elsewhere) but which pulls in
hundreds of sources. The version is `1.4.2-1+1yohane1` (decision 41); its Architecture: all packages are Yohane's
builds too (indep stage).

**Restore** each one as its chain gets built: remove its line from the patch and `drop-build-deps`.

## No installed tests (2026-12-17)

`build-profiles` holds `noinsttest`: the `pipewire-tests` package, and with it the SDL 2 test tools (`-Dsdl2`), aren't
built. SDL 2 (sdl2-compat over SDL 3) needs PipeWire itself, so this breaks that cycle; nothing in a normal system
uses the installed tests.

**ROC too (same day):** the ROC streaming modules (`-Droc`, network audio between machines) need roc-toolkit,
whose build needs ragel and through it TeX Live. The patch now also configures `-Droc=disabled`, and `drop-build-deps`
removes `libroc-dev`.

The first build with ROC off stopped in dh_install, because `libpipewire-0.3-modules.install` lists the two ROC
modules; the patch now removes those two lines too.

The patch changed (ROC) after an indep build had used the earlier version, so `revision` is 2: `1.4.2-1+1yohane2`
for the stage4 and indep builds alike (one source, one version).
