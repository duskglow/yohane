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
