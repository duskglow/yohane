Source: libsndfile
Applies-To: 1.2.2-2+deb13u1 (excalibur)
Kind: bootstrap-profile
Status: MP3 restored 2026-12-14

# libsndfile

**The loop.** libsndfile reads and writes MP3 through LAME (`libmp3lame-dev`) and mpg123 (`libmpg123-dev`). Both of
those need libsndfile first: lame build-depends on `libsndfile1-dev`, and mpg123 on `libpulse-dev`, whose source
(pulseaudio) build-depends on `libsndfile1-dev`. Debian's archive already has all of them, so Debian never meets this
loop. Yohane meets it in the Xfce batch (batch 6, 2026-12-14).

**How.** The first build uses the build profile `pkg.libsndfile.nompeg3` that the package already defines
(`build-profiles`). It drops only the two MP3 build dependencies, so that build can't read or write MP3. Nothing else
changes.

**Restore.** Once lame and mpg123 are in the archive: remove `build-profiles`, bump `rebuild` (same-version rebuild,
`+0yohaneN`), and build again with MP3.

## MP3 restored (2026-12-14)

lame and mpg123 are in the archive now, so `build-profiles` is removed and libsndfile builds with MP3 again.
Same-version rebuild: `rebuild` 2, so `+0yohane2`, which sorts above the `+0yohane1` built without MP3.
