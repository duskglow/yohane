Source: gst-plugins-bad1.0
Applies-To: 1.26.2-3+deb13u4
Kind: dependency trim
Status: active

# gst-plugins-bad1.0

## Without seven heavy plugins (2026-12-17)

Media batch trims (decision 24: heavy optional features off). These plugins' libraries pull in hundreds of sources
Yohane doesn't build yet: OpenCV (computer vision, with GDAL and VTK under it), WPE (a web view, WebKit), zbar
(barcode scanning), Kate (Ogg Kate subtitles, whose tools need wxPython), ONNX Runtime (machine learning), OpenNI2
(depth cameras, needs a JDK) and LDAC (Sony's Bluetooth codec, needs Android's build tools).

`patches/0001-no-heavy-plugins.patch` removes the `gstreamer1.0-opencv`, `gstreamer1.0-wpe` and
`libgstreamer-opencv1.0-0` packages (debian/rules then disables OpenCV and WPE itself), drops the -dev package's
dependencies on them, configures `-Dzbar -Donnx -Dopenni2 -Dldac` disabled, and drops the matching
`dh_install`/`dh_makeshlibs` lines. `drop-build-deps` removes their build dependencies. All other plugins build as in
Debian. The version is `1.26.2-3+deb13u4+1yohane1` (decision 41).

**Restore** each as its library gets built: remove it from the patch and `drop-build-deps`.

**Flite too (same day):** the `flite` source's build needs TeX Live; the patch now also configures
`-Dflite=disabled` and `drop-build-deps` removes `flite-dev`.

GStreamer 1.26 has no Kate plugin any more (meson stopped on `Unknown options: "kate"`), so the patch no longer
configures `-Dkate`; dropping `libkate-dev` from the build dependencies is all Kate needs.

The next build stopped in dh_install: `gstreamer1.0-plugins-bad.install` still lists the Flite and zbar
plugins, so the patch now removes those two lines too. (OpenNI2, ONNX and LDAC are installed from
debian/rules, which the patch already covers.)
