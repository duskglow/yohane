Source: pythran
Applies-To: 0.17.0+ds-1
Kind: build-fix
Status: 0001 active

# pythran

The ahead-of-time Python-to-C++ compiler. Yohane builds it for scipy, in batch 5 (printing and the graphics base,
2026-12-12).

## 0001: `debian/rules` loads the sphinxdoc addon only when docs are built

**Problem.** The same as xsimd's 0001. Every Yohane build uses the `nodoc` profile (decision 15). pythran marks its
documentation build dependencies `<!nodoc>`, and its docs step already honours `nodoc`, but
`dh $@ --with python3,sphinxdoc` runs for every target. Without sphinx installed, dh can't load the addon, and the
build stops at `dh clean`:

```
dh: error: unable to load addon sphinxdoc: Can't locate Debian/Debhelper/Sequence/sphinxdoc.pm in @INC
```

**Change.** `0001-rules-nodoc-no-sphinxdoc.patch` passes `--with sphinxdoc` only when `nodoc` isn't set. A normal
build is unchanged. The HTML docs go in `python-pythran-doc` (`Architecture: all`), which Yohane imports rather than
builds.

**Version.** Patched, so `0.17.0+ds-1+1yohane1` (decision 41). Checked with `dpkg --compare-versions`: above
`0.17.0+ds-1` and any `+0yohaneN`, below `0.17.0+ds-2`, `0.17.0+ds-1.1` and `0.17.0+ds-1+deb13u1`.
