Source: tinygltf
Applies-To: 2.9.5+dfsg-1
Kind: bootstrap
Status: active

# tinygltf

`catch` is marked `<!nocheck>` in `debian/control`. `build-profiles` sets `nocheck`.

## Temporary libniji#48 workaround (2026-12-24)

`0001-libniji-assert-visibility.patch` removes the `#pragma GCC visibility push(hidden)` wrapper around `<nlohmann/json.hpp>` until `duskglow/libniji#48` is fixed.
