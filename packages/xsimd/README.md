Source: xsimd
Applies-To: 13.2.0-1
Kind: build-fix
Status: 0001 active

# xsimd

C++ SIMD wrappers (header-only). Yohane builds it for pythran, which scipy needs, in batch 5 (printing and the
graphics base, 2026-12-12).

## 0001: `debian/rules` loads the sphinxdoc addon only when docs are built

**Problem.** Every Yohane build uses the `nodoc` profile (decision 15). xsimd marks its documentation build
dependencies (`python3-sphinx`, `python3-breathe`, `python3-sphinx-rtd-theme`) `<!nodoc>`, and its docs step
already honours `nodoc`, but `dh $@ --with sphinxdoc` runs for every target. Without sphinx installed, dh can't load
the addon, and the build stops at `dh clean`:

```
dh: error: unable to load addon sphinxdoc: Can't locate Debian/Debhelper/Sequence/sphinxdoc.pm in @INC
```

**Change.** `0001-rules-nodoc-no-sphinxdoc.patch` passes `--with sphinxdoc` only when `nodoc` isn't set. A normal
build is unchanged. The HTML docs go in `xsimd-doc` (`Architecture: all`), which Yohane imports rather than builds.
