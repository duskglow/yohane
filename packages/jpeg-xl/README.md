Source: jpeg-xl
Applies-To: 0.11.2-0.1~deb13u3
Kind: build-profile
Status: active

# jpeg-xl

## Without the Java bindings (2026-12-17)

Yohane builds jpeg-xl with Debian's own `nojava` profile (`build-profiles`), which leaves out `libjpegxl-java` and the
JDK it needs. The library and tools build as in Debian. Media batch (ffmpeg's JPEG XL support).

**Restore** once a JDK is built: remove `build-profiles`.
