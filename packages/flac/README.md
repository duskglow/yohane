Source: flac
Applies-To: excalibur
Kind: build-fix
Status: drop-build-deps + build-profiles (nodoc) active; no patch needed (2026-12-14)

# flac

**Problem.** `debian/control` build-depends on `pandoc` unconditionally, for documentation only. pandoc is a
Haskell program, so it would pull ghc and about 260 Haskell libraries into the bootstrap on libniji (decision 14).

**Change (planned).** Mark `pandoc` `<!nodoc>` and skip the pandoc-generated documentation under the `nodoc` build
profile, which Yohane uses for this package (`build-profiles`). `drop-build-deps` declares that the patch removes
`pandoc`, so tier planning (`tools/builddeps`) already leaves it out.

**Reverted** when ghc is brought up on libniji (the later milestone in decision 14).

**Done (2026-12-14, Xfce batch).** No patch turned out to be needed: upstream's configure only builds the man
pages when it finds pandoc, and `debian/rules` already creates the empty man directory, which is how Debian builds
flac on i386 and the ports without pandoc. So `drop-build-deps` alone does it. `flac` ships without `flac.1` and
`metaflac.1` until pandoc is built. `drop-build-deps` changes the source, so the version is `+1yohane1`.
