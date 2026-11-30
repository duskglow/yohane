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
