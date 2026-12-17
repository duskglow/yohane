Source: libbluray
Applies-To: 1:1.3.4-1
Kind: dependency trim
Status: active

# libbluray

## Without BD-J (2026-12-17)

BD-J, the Java runtime for Blu-ray disc menus (`libbluray-bdj`), needs a JDK, which Yohane doesn't build yet.
`patches/0001-no-bdj.patch` removes the `libbluray-bdj` package; debian/rules then configures `--disable-bdjava-jar`
itself. `drop-build-deps` removes `default-jdk`, `ant` and `javahelper`. Blu-ray playback without Java menus works
as before. Media batch (ffmpeg, GStreamer). The version is `1:1.3.4-1+1yohane1` (decision 41).

**Restore** once a JDK is built: remove the patch and `drop-build-deps`.

The first build then stopped at "could not find jni.h": debian/rules always exports `JDK_HOME` to the default JDK. With
`JDK_HOME` unset, configure uses the JNI headers libbluray bundles (`jni/`), so the patch also comments out that
export. The library keeps its BD-J bridge, which works if a Java runtime and the BD-J jar are ever installed.
