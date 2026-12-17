Source: gssdp
Applies-To: excalibur
Kind: build-fix
Status: active

# gssdp

**Problem.** `debian/control` build-depends on `pandoc` unconditionally, for documentation only. pandoc is a
Haskell program, so it would pull ghc and about 260 Haskell libraries into the bootstrap on libniji (decision 14).

**Change (planned).** Mark `pandoc` `<!nodoc>` and skip the pandoc-generated documentation under the `nodoc` build
profile, which Yohane uses for this package (`build-profiles`). `drop-build-deps` declares that the patch removes
`pandoc`, so tier planning (`tools/builddeps`) already leaves it out.

**Reverted** when ghc is brought up on libniji (the later milestone in decision 14).

## The patch, written (2026-12-17)

First built in the media batch (gupnp, for GStreamer's network plugins). With `pandoc` dropped, configure still
failed: debian/rules always passes `-Dgtk_doc=true`, and the man pages need pandoc. So
`patches/0001-honour-nodoc.patch` configures `-Dgtk_doc=false -Dmanpages=false` under nodoc. The libraries and
`gssdp-tools` are unchanged. The version is `1.6.4-1~deb13u1+1yohane1` (decision 41).

The first build of the patch then stopped in dh_install: `gssdp-tools.install` lists `usr/share/man`, which is
empty under nodoc. The patch now creates that directory before dh_install under nodoc.
