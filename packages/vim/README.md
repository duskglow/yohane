Source: vim
Applies-To: excalibur
Kind: bootstrap
Status: partly restored 2026-12-17 (GTK 3, sounds, Ruby back; Motif out)

# vim

**Bootstrap only (decision 16).** During the bootstrap, Yohane builds vim without the GUI flavours (GTK, Motif) and event sounds (pulls libcanberra, samba's libtdb, PulseAudio, bluez).
This keeps large build-dependency chains out of the minimal bootstrap set (found with
`tools/builddeps`' chain report, `T2.why`).

**How:** built with the Debian build profile(s) `pkg.vim.noruby` the package already defines; a patch removes `libgtk-3-dev`, `libmotif-dev`, `libcanberra-dev` from `debian/control` and disables what needs them.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## Stage 2: dropped build dependencies (locales-all)

locales-all comes from glibc, which Yohane does not build; libniji provides no locales-all. It is test-only (<!nocheck>).

Found by stage 2, whose build root holds only Yohane's archive (design section 4): stage 1 could still install these from Devuan.

**Patch `0001-no-gui-variants.patch` (written 2026-11-25):** removes `vim-gtk3` and `vim-motif` from `VARIANTS` in
`debian/rules`, and the `vim-gtk3`, `vim-motif` and `vim-athena` (transitional, to vim-motif) packages from
`debian/control`. Stage 1 never applied the drop list; stage 2 did, and the GTK 3 variant's configure failed
("could not configure X"). vim, vim-nox and vim-tiny are unchanged; `vim-gui-common` stays (its GUI recommends are
simply absent).

## Partly restored (2026-12-17): GTK 3, event sounds and Ruby

GTK 3, libcanberra and Ruby are built, so `vim-gtk3` (gvim) is back, with event sounds and the Ruby interface in every
variant. `build-profiles` (`pkg.vim.noruby`) is removed, and `drop-build-deps` now holds only `locales-all` (glibc's,
test-only). `patches/0001-no-gui-variants.patch` is replaced by
`patches/0001-no-motif.patch`, which drops only `vim-motif` and the transitional `vim-athena`. The version is
`2:9.1.1230-2+deb13u2+1yohane1` (decision 41), which sorts above the `...+deb13u2yohane1` builds that shipped, for the
indep packages (vim-runtime, vim-common, vim-doc, vim-gui-common) too (checked with `dpkg --compare-versions`).

**Fix (same day):** the first build stopped at vim-gtk3's configure ("could not configure X"): it needs the X
toolkit headers from `libxt-dev`, which Debian's build gets only as a dependency of `libmotif-dev`. So the patch
now replaces `libmotif-dev` with `libxt-dev` in the build dependencies (and `libmotif-dev` left `drop-build-deps`).

**Restore the rest** once Motif is built: remove the patch.

The libxt-dev fix changed the patched source after its indep packages had built, so `revision` is 2:
`2:9.1.1230-2+deb13u2+1yohane2` for the stage4 and indep builds alike (one source, one version).
