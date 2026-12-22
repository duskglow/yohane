Source: qtchooser
Applies-To: 66-2
Kind: bootstrap-profile
Status: active

# qtchooser

Wrapper to select between Qt development binary versions; required at run time by `qtbase5-dev`, `qt5-qmake`,
and `qtbase5-dev-tools`.

**How:** `build-profiles` sets Debian's `stage1` profile to break the circular test dependency
(`qtbase5-dev <!stage1 !nocheck>`).

**Restore** after `qtchooser` is in the archive: remove `build-profiles` if desired (binary output is identical).
