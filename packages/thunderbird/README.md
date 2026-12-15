Source: thunderbird
Applies-To: 1:153.9.0esr-1~deb13u1
Kind: toolchain choice
Status: 0001 active (alpha 4 desktop)

# thunderbird

Thunderbird is the desktop's mail client. Like Firefox ESR, Debian builds it with `rustc-web`/`cargo-web`, a newer
Rust toolchain packaged beside the release's own. Yohane's rustc is already 1.95, newer than the 1.90 this
Thunderbird needs, so 0001 builds it with `rustc`/`cargo` instead, saving a second Rust and LLVM 22 (the same
choice as firefox-esr's 0001). Permanent while our rustc stays new enough.

Its Architecture: all packages (the language packs) are Yohane builds too, from the indep stage. Their
Build-Depends still ask for rustc and cargo >= 1.90, which stage 1's root cannot give (Devuan's rustc is 1.85),
so `indep-root` builds them in the stage 4 root, as for firefox-esr.
