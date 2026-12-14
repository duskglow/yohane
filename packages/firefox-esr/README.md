Source: firefox-esr
Applies-To: 153.9.0esr-1~deb13u1
Kind: toolchain choice
Status: 0001 active (batch 7, decision 45)

# firefox-esr

Firefox ESR is the desktop's web browser. Debian builds it with `rustc-web`/`cargo-web`, a newer Rust
toolchain packaged beside the release's own (it Provides `rustc` and installs in the same place). Yohane's
rustc is already 1.95 (decision 36), newer than the 1.90 this Firefox needs, so 0001 builds it with
`rustc`/`cargo` instead, saving a second Rust and LLVM 22. Permanent while our rustc stays new enough.
