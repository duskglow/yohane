Source: openssh
Applies-To: excalibur
Kind: bootstrap-profile
Status: restored 2026-12-17 (full build)

# openssh

**Bootstrap only (decision 16).** During the bootstrap, Yohane builds openssh without the GNOME askpass helper (pulls GTK and about 200 sources).
This keeps large build-dependency chains out of the minimal bootstrap set (found with
`tools/builddeps`' chain report, `T2.why`).

**How:** built with the Debian build profile(s) `pkg.openssh.nognome` the package already defines.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## Restored (2026-12-17)

`build-profiles` (`pkg.openssh.nognome`) is removed and the package builds as in Debian. `ssh-askpass-gnome`, the GTK 3 passphrase dialog, is back. GTK 3 is built. It's a same-version rebuild:
`rebuild` 2 gives `+0yohane2`, which sorts above the `+0yohane1` bootstrap build (checked with `dpkg --compare-versions`).
