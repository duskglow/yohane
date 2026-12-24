Source: libdbi
Applies-To: 0.9.0-6.1 (excalibur)
Kind: dependency trim (decision 24)
Status: active

# libdbi

Added in batch 2 of the new packages (2026-12-06), for lighttpd's database-backed virtual hosts (mod_vhostdb_dbi).

## Without the manual's toolchain (2026-12-06)

**Permanent while Yohane builds with nodoc.** `docbook-dsssl` and `texlive-formats-extra` are only for the
`libdbi-doc` manual, but they aren't marked `<!nodoc>`, so they brought texlive and its font stack (harfbuzz,
pango, librsvg, graphite2, ...) into batch 2: about 17 new sources.

**How:** `drop-build-deps` lists both; `tools/buildone` removes them with `tools/trimcontrol`. Patch
`0001-nodoc.patch` (2026-12-07) makes the build honour the `nodoc` profile, which Debian's packaging doesn't:
`debian/rules` passes `--disable-docs` to configure under nodoc (otherwise `make` runs openjade and fails),
and `libdbi-doc` gets `Build-Profiles: <!nodoc>`.

**Restore** in the full pass that builds documentation: drop the patch and `drop-build-deps`.

## Restored (2026-12-24)

With TeX Live (`texlive-formats-extra`) and `docbook-dsssl` available, `drop-build-deps` and
`0001-nodoc.patch` are removed; `libdbi` builds unmodified at `0.9.0-6.1+0yohane1`.
