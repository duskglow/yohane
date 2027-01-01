# modalis

Packaging for [Modalis](https://github.com/duskglow/modalis), a clean-room Rust Vim-spec text editor and scriptable text-processing pipeline.

Produces two binary packages:
- **`modalis-cli`**: `/usr/bin/modalis` (terminal TUI + CLI pipeline, no GUI dependencies; suitable for server installs).
- **`modalis`**: `/usr/bin/modalis-app` (Tauri 2 desktop editor, built with `--no-default-features --features custom-protocol` and `MODALIS_PACKAGED_BY="Yohane Linux"` so updates are managed via APT).

**License:** MIT OR Apache-2.0.
