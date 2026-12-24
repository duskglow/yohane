Source: hyphen
Applies-To: 2.8.8-7
Kind: bootstrap
Status: active

# hyphen

Built for WebKit2GTK (`libhyphen-dev`).

`drop-build-deps` removes `texlive-base`, which is only needed to regenerate the `Architecture: all` `hyphen-en-us`
dictionary data (`hyphen-en-us` is imported from Debian). `libhyphen0` and `libhyphen-dev` build unchanged.

**Restore** once TeX Live is built: remove `drop-build-deps` and keep the source in the `+1` series with
`keep-plus1` and `revision` 2 (decision 43).

## Restored (2026-12-24)

With TeX Live built, `drop-build-deps` and `0001-no-dic-in-arch-build.patch` are removed;
`keep-plus1`, `revision` 2, and `indep-root: stage4` restore both the library and `hyphen-en-us`
at `2.8.8-7+1yohane2` (decision 43).
