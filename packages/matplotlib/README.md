# matplotlib

## Dropped build dependencies (`locales-all`, `python3-sphinx-gallery`) and `nocheck` profile

`matplotlib` build-depends on `locales-all` (unannotated, used for locale tests)
and on `python3-contourpy <!nocheck>` / `python3-pikepdf <!nocheck>` (cyclic with
`matplotlib`). `locales-all` is glibc's precompiled locale archive and is not
provided by libniji. In `Build-Depends-Indep`, `python3-sphinx-gallery` is
annotated `<!stage1> <!nodoc>` (an OR condition, so it remains active under
`nodoc` alone even though docs are not built). Building with `drop-build-deps`
and `build-profiles: nocheck` breaks the test cycle and removes the glibc-only
and doc-only build dependencies without patching upstream code; `indep-root: stage4`
keeps `python-matplotlib-data` version-aligned.
