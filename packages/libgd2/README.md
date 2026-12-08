Source: libgd2
Applies-To: 2.3.3-14~deb13u3 (excalibur)
Kind: dependency trim (decision 24)
Status: active

# libgd2

Added in batch 2 of the new packages (2026-12-06), for nginx's image-filter module.

## 0001: no HEIF or AVIF (0001-no-heif-avif.patch, 2026-12-06)

**Permanent for the server set (decision 24).** Yohane builds libgd without HEIF and AVIF image support. JPEG, PNG,
GIF, WebP, TIFF and the rest are unchanged.

**Why:** HEIF and AVIF bring the video codec stack into the build (libheif, libavif, x265, svt-av1, libvpx, aom,
dav1d, libde265, libgav1, and rav1e with cargo-c, which is Rust): about 15 of batch 2's new sources, all for two
image formats a server's image filter rarely sees.

**How:** debian/rules chooses `--with-heif`/`--with-avif` by the OS codename; the patch makes it
`--without-heif --without-avif` always, and drops `libavif-dev` and `libheif-dev` from Build-Depends and from
`libgd-dev`'s Depends (so building against libgd doesn't pull them either). It also drops `libvpx-dev` from `libgd-dev`'s Depends (2026-12-07, revision 2): libgd doesn't use libvpx at all (configure has no VPX option; WebP comes from libwebp), it's a leftover in Debian's control, and it made `libgd-dev` uninstallable without the codec stack, which blocked nginx. Debian has a `pkg.libgd2.noheif`
profile for HEIF only; one patch covers both.

**Restore** when the codecs join the release: drop the patch.
