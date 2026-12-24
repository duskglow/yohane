Source: subversion
Applies-To: 1.14.5-3 (excalibur)
Kind: dependency trim (decision 24)
Status: partly restored 2026-12-23 (JavaHL restored; nokde kept)

# subversion

Added in batch 2 of the new packages (2026-12-06), mainly for `git-svn` (`libsvn-perl`) and the `svn` client.

## Without KDE Wallet and Java (2026-12-06)

**Permanent for the server set (decision 24).** Yohane builds subversion with Debian's own build profiles
`pkg.subversion.nokde` and `pkg.subversion.nojava`, so there is no KDE Wallet password store
(`libsvn-kwallet`-style support) and no Java bindings (`libsvn-java`).

**Why:** the KDE Wallet support pulls Qt 5 and the KDE Frameworks into the build, and through them the graphics
and desktop stack: about 420 of the 574 new sources batch 2 would otherwise need (`tools/builddeps` chain report).
The Java bindings pull a JDK. A server's svn client stores credentials in its own files or the desktop-free
keyring support, which stays.

**How:** `build-profiles` lists both profiles; `tools/buildone` passes them to sbuild and `tools/builddeps` uses
them for the closure. Debian's packaging handles both, so no patch is needed.

**Restore** if Yohane ships a desktop or Java: remove the profile from `build-profiles`.

## Restored (2026-12-23)

Removed `pkg.subversion.nojava` from `build-profiles` now that OpenJDK 21 is in the archive; set `rebuild` to 2.
