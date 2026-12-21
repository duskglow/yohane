Source: php8.4
Applies-To: 8.4.29-1~deb13u1
Kind: bootstrap
Status: active

# php8.4

## Dropped build dependency: locales-all (2026-12-21)

**Problem.** php8.4 build-depends on `locales-all | language-pack-de` for locale-related test cases.
Debian's `locales-all` is glibc's precompiled locale set and depends on glibc's `libc-l10n`; libniji provides no
`locales-all` package.

**Change.** `drop-build-deps` removes `locales-all` (the same workaround used for `accountsservice`, `gawk`, and
`liblocale-gettext-perl`). All SAPIs (CLI, FPM, Apache2 module, CGI, embed, phpdbg) and all extensions build
unchanged. `indep-root` is set to `stage4` so the `Architecture: all` metapackages (`php8.4`, `php8.4-xsl`)
build against the stage 4 archive.
