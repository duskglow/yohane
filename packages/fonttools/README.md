Source: fonttools
Applies-To: 4.57.0-1+deb13u1
Kind: build-profile
Status: active (bootstrap)

# fonttools

The font file library and tools (`python3-fonttools`). Yohane builds it in batch 5 (printing and the graphics base,
2026-12-12), for graphite2 and harfbuzz.

**The loop.** fonttools' tests build-depend on `python3-glyphslib`, `python3-ufo2ft`, `python3-ufolib2` and
`python3-fs`, which all depend on `python3-fonttools`, and on `python3-scipy`, which waits on pythran. Debian's archive
already has them, so Debian never meets this.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). All of those build dependencies are marked
`<!nocheck>`; only the tests are skipped, and the packages are the same.

**Restore** once fonttools and scipy are in the archive: remove `build-profiles`, bump `rebuild` (same-version
rebuild, `+0yohaneN`), and rebuild with the tests.

## Tests still off (2026-12-13)

We tried giving the tests back once python3-glyphslib and python3-ufo2ft were in the archive, but their own
dependencies aren't: defcon, fontMath, ufonormalizer, booleanOperations, glyphsinfo, openstep-plist and cffsubr.
cffsubr needs afdko, which needs antlr4 and so Java. That's a lot to bring in for one package's tests, so
`nocheck` stays until Java is in the archive for its own sake.
