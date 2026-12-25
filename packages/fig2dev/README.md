Source: fig2dev
Applies-To: 1:3.2.9a-4
Kind: build-fix
Status: active

# fig2dev

`debian/control` marks `ghostscript <!nodoc>`, which causes `configure` to compile `fig2dev`
without Ghostscript/PDF output support under `nodoc` (breaking `ragel`'s `fig2dev -L pdf`).
`0001-ghostscript-unconditional.patch` keeps `ghostscript` unconditional, and `revision: 2`
(`1:3.2.9a-4+1yohane2`) sorts above `+1yohane1`. `nocheck` skips 3 upstream testsuite failures
(20, 82, 83) in the chroot environment.
