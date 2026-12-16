Source: nvme-cli
Applies-To: 2.13-2
Kind: trim
Status: drop-build-deps active (server tools, 2026-12-16)

# nvme-cli

The NVMe management tool, a default on Yohane's server image (owner 2026-12-16: tools you need when the network is
down and you can't install anything).

`isort`, `mypy` and `python3-autopep8` only lint and format-check nvme-cli's Python test scripts: `tests/meson.build`
looks them up with `find_program(..., required: false)` and skips those checks when they're missing. None of the
three is in Yohane yet, so `drop-build-deps` drops them; the build and the rest of the tests are unchanged.

Restore when the three are in Yohane (bump `revision`).
