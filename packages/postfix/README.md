Source: postfix
Applies-To: 3.10.13-0+deb13u1 (excalibur)
Kind: build fix
Status: active

# postfix

Added in batch 2 of the new packages (2026-12-06).

## 0001: man1 under nodoc (0001-nodoc-man1.patch, 2026-12-08)

**Until Yohane builds documentation.** Yohane builds with the `nodoc` profile, so `dh_installman` installs nothing
and never creates `usr/share/man/man1` in the package tree. Debian's `debian/rules` then writes the generated
`postfix-collate.1` there with a shell redirect, which fails ("Directory nonexistent") and stops the build.

**How:** one line in `override_dh_install-arch` creates the directory before `txt2man` runs. The page ships as
generated (uncompressed), which is harmless.

**Restore** when documentation is built: drop the patch (then `dh_installman` creates the directory first anyway).
