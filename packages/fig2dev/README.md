Source: fig2dev
Applies-To: 1:3.2.9a-4
Kind: build-fix
Status: active

# fig2dev

Rebuilt in stage4 with `ghostscript` support (needed by `ragel` PDF diagram generation).
`revision: 2` (`1:3.2.9a-4+0yohane2`) sorts above the earlier pre-ghostscript `+0yohane1` build.
`nocheck` skips 3 upstream testsuite failures (20, 82, 83) in the chroot environment.
