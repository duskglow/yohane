Source: playerctl
Applies-To: 2.4.1-3
Kind: build-fix
Status: active

# playerctl

**Problem.** `debian/control` build-depends on `pandoc` unconditionally to generate the `playerctld.1` manpage.
`pandoc` is a Haskell program and is deferred until GHC is brought up on libniji (decision 14).

**Change.** Drop `pandoc` from `Build-Depends`, build with `nocheck nodoc`, and guard `playerctld.1` generation and `dh_installman` under `nodoc`.

**Revert** when `pandoc` is available in Yohane.
