Source: gdb
Applies-To: 16.3-1
Kind: bootstrap
Status: restored 2026-12-17 (source highlighting back; keep-plus1)

# gdb

## T2 trim (2026-11-24): source highlighting

**Bootstrap only (decisions 16 and 24).** Yohane builds gdb without GNU source-highlight, which colours source
listings. source-highlight is built on Boost.Regex, and Debian's Boost packaging builds Boost.MPI unconditionally,
so keeping it would put all of Boost and an MPI implementation into T2. gdb's configure detects the library and
builds without it; gdb still styles output with its own Python-free fallback.

**How:** `drop-build-deps` lists `libsource-highlight-dev`, applied by `tools/trimcontrol`.

**Restore** in the full pass, when Boost is built in full: remove that line.

## Restored (2026-12-17): source highlighting

GNU source-highlight is built (with Boost), so `drop-build-deps` is removed and gdb is built as in Debian, colouring
source listings again. With nothing left to apply, the source would go back to plain `16.3-1`, and its indep
packages would sort below the `16.3-1yohane1` builds that shipped. So `keep-plus1` (decision 43) keeps it in the
`+1` series: `16.3-1+1yohane1` (indep) and `16.3-1+1yohane1+0yohane1`, both above what shipped and below Debian's next
revision (checked with `dpkg --compare-versions`).
