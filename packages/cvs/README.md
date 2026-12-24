Source: cvs
Applies-To: excalibur
Kind: bootstrap
Status: active

# cvs

## T2 trim (2026-11-24): the documentation build

**Bootstrap only (decisions 16 and 24).** Yohane builds cvs without the documentation build, because it pulls in texlive. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** `drop-build-deps` lists `texlive-base`; `tools/buildone` removes them from `debian/control` with `tools/trimcontrol`. The binary packages that need them may then fail to build; if so, a patch under `patches/` drops them from `debian/control` too, and this section says which.

**Restore** in the full pass, or when a package Yohane ships needs it: remove those names from `drop-build-deps`.

## Restored (2026-12-24)

With TeX Live built, `drop-build-deps` is removed; `cvs` now builds unmodified at
`2:1.12.13+real-30+0yohane1` (strictly greater than the earlier `2:1.12.13+real-30yohane1+0yohane1`).
