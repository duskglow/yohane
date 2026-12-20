Source: base-files
Applies-To: excalibur
Kind: identity
Status: 0001 active

# base-files

## 0001: Yohane Linux identification

Design section 10 ("What makes it Yohane rather than Devuan") and decision 19 (the full name, "Yohane Linux",
wherever the distribution is named to people). The patch changes only the files that name the system:

- `etc/os-release` (installed as `/usr/lib/os-release`, linked from `/etc/os-release`): `NAME="Yohane Linux"`,
  `ID=yohane`, `ID_LIKE="devuan debian"`, `VERSION_CODENAME=snowhalation`, `VERSION_ID="0"` and
  `VERSION="0 alpha 1 (snowhalation)"` (the first alpha release, owner 2026-11-30), and URLs pointing at this
  repository.
- `etc/issue` and `etc/issue.net` (the login banners): `Yohane Linux 0 alpha 1 (snowhalation)`.
- `share/motd`: the standard notice, naming Yohane Linux.

Kept on purpose:

- `/etc/debian_version` and `/etc/devuan_version`: tools read them to detect a Debian- or Devuan-like system, which
  is what `ID_LIKE` says Yohane is.
- The dpkg vendor (`/etc/dpkg/origins/default` still points at `devuan`): some `debian/rules` files test the vendor,
  so changing it could change how packages build. That is a separate decision.

## Alpha 2 (2026-12-08): revision 2

The identity strings now name alpha 2: `PRETTY_NAME`, `VERSION="0 alpha 2 (snowhalation)"` and the login banners.
`revision` is 2, so the source becomes `...yohane2`. Systems that upgrade from alpha 1 or 1.1 report alpha 2,
which matches the packages they then have. `VERSION_ID` stays "0".

## Alpha 3 (2026-12-14): revision 3

The identity strings name alpha 3 (the first release with a desktop image). `revision` is 3, so the source becomes
`...yohane3`. Systems that upgrade from earlier alphas report alpha 3, which matches the packages they then have.
`VERSION_ID` stays "0".

## Alpha 4 (2026-12-16): revision 4

The identity strings name alpha 4 (the web browser and Debian's fuller Xfce desktop). `revision` is 4, so the source
becomes `...yohane4`. Systems that upgrade from earlier alphas report alpha 4, which matches the packages they then
have. `VERSION_ID` stays "0".

## Alpha 4.1 (2026-12-20): revision 5

The identity strings name alpha 4.1 (bare-metal firmware in `non-free-firmware`, kernel 6.12.122, security updates,
and the `mate-polkit` Xfce autostart fix). `revision` is 5, so the source becomes `...yohane5`. `VERSION_ID` stays "0".
