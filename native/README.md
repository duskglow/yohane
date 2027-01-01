# Yohane's own packages

`packages/` holds Yohane's changes to Devuan source packages. This directory holds the source packages that are
Yohane's own, with no Devuan source behind them. Each directory is a complete native source package (`debian/` plus
whatever it builds from), with a README.md saying what it ships, how it is built and its licence.

| Source | What |
|---|---|
| [yohane-artwork](yohane-artwork/) | GRUB theme, login background and wallpapers with the mascot, and the settings that turn them on in the desktop image. **The artwork is not free software** (see its README). |
| [yohane-linux-tools](yohane-linux-tools/) | The kernel's tools (perf, bpftool, cpupower, usbip, rtla), built from Debian's own `linux` source with the kernel left as Debian's. Not a copy of the source: `build.sh` makes it from Debian's verified `linux` source with `mksrc.py` (see its README). |
| [modalis](modalis/) | Clean-room Rust Vim-spec text editor: `modalis-cli` (zero-GUI TUI/CLI pipeline for servers and desktops) and `modalis` (Tauri 2 desktop editor). MIT OR Apache-2.0. |
| [hikariterm](hikariterm/) | Tauri 2 terminal emulator with SSH, SFTP, AI assistance, and `/usr/bin/hikariterm-mcp` bridge. Apache-2.0. |
