# matplotlib

## Dropped build dependency (`locales-all`) and `nocheck` profile

`matplotlib` build-depends on `locales-all` (unannotated, used for locale tests)
and on `python3-contourpy <!nocheck>` / `python3-pikepdf <!nocheck>` (cyclic with
`matplotlib`). `locales-all` is glibc's precompiled locale archive and is not
provided by libniji. Building with `drop-build-deps: locales-all` and
`build-profiles: nocheck` breaks the test cycle and removes the glibc-only build
dependency without patching upstream code; `indep-root: stage4` keeps
`python-matplotlib-data` version-aligned.
