Source: accountsservice
Applies-To: 23.13.9-7
Kind: bootstrap
Status: active (batch 7, decision 45)

# accountsservice

mate-polkit, the desktop's polkit agent, depends on accountsservice, so batch 7 builds it.

**Problem.** accountsservice build-depends on `locales-all` (unannotated, though only its tests use the locales).
Debian's `locales-all` is glibc's precompiled locale set and depends on glibc's `libc-l10n`; libniji has no such
package, so the build failed at install-deps.

**Change.** `drop-build-deps` lists `locales-all`, as for gawk.

**Restore** when libniji (or Yohane) provides precompiled locales, or the tests' locale setup generates the few
locales they need with libniji's `localedef`.
