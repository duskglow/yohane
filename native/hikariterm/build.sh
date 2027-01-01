#!/bin/bash
# build.sh TAG [DEBVER]: fetch duskglow/hikariterm at TAG, vendor Rust crates and static UI bundle into
# hikariterm_<UP>.orig.tar.xz, build in stage 4 sbuild root against libniji, and gate with elfgate.
# Set PREBUILT_UI_DIST=/path/to/hikariterm-ui-dist.tar.gz if pnpm is not installed on the build host.
set -eu
. ~/aqours/env
TAG=${1:-v0.2.0}
UP=${TAG#v}
DEBVER=${2:-${UP}-1yohane1}
R=~/aqours/repo
git -C "$R" pull -q --ff-only
export PATH="$HOME/.cargo/bin:$PATH"

out=$HOME/aqours/out/native/hikariterm
rm -rf "$out"; mkdir -p "$out/work"; cd "$out"

git clone --depth 1 --branch "$TAG" https://github.com/duskglow/hikariterm.git "work/hikariterm-$UP"
rm -rf "work/hikariterm-$UP/.git"

if [ -n "${PREBUILT_UI_DIST:-}" ] && [ -f "$PREBUILT_UI_DIST" ]; then
  tar -xzf "$PREBUILT_UI_DIST" -C "work/hikariterm-$UP/ui"
else
  pnpm --dir "work/hikariterm-$UP/ui" install --frozen-lockfile
  pnpm --dir "work/hikariterm-$UP/ui" run build
  rm -rf "work/hikariterm-$UP/ui/node_modules"
fi

(
  cd "work/hikariterm-$UP"
  mkdir -p .cargo
  cargo vendor --locked vendor > .cargo/config.toml
)

tar -cJf "work/hikariterm_${UP}.orig.tar.xz" -C work "hikariterm-$UP"
cp -a "$R/native/hikariterm/debian" "work/hikariterm-$UP/debian"
(cd "work/hikariterm-$UP" && dpkg-source -b .) > dpkg-source.log 2>&1 || { tail -30 dpkg-source.log; exit 1; }
mv work/hikariterm_*.orig.tar.xz work/hikariterm_*.dsc work/hikariterm_*.debian.tar.* .
rm -rf work
dsc=$(ls "$out"/hikariterm_*.dsc)
echo "dsc: $dsc"

export SLOT_PIN_BIN=/bin/true
set +e
SLOT_MAX_MIN=180 SLOT_SIZE=L "$HOME/bin/slots" 4 "yohane:native:hikariterm" \
  timeout --kill-after=5m 3h \
  sbuild --chroot="$YOHANE_CHROOT_STAGE4" --dist=excalibur --arch-any --no-arch-all \
    --profiles=nobiarch,nodoc \
    --extra-repository="deb $YOHANE_ARCHIVE/stage4 stage4 main" \
    --extra-repository="deb $YOHANE_ARCHIVE imported main" \
    --chroot-setup-commands="printf 'Package: *\\nPin: release n=stage4\\nPin-Priority: 500\\n' > /etc/apt/preferences.d/yohane-stage4" \
    "$dsc" > sbuild.out 2>&1
rc=$?
set -e
echo "sbuild rc=$rc"
[ "$rc" = 0 ] || { tail -50 "$out"/*.build 2>/dev/null || true; exit 1; }

allowed="${YOHANE_CHROOT_STAGE4%.tar.zst}.allowed-2.4x"
[ -e "$allowed" ] || allowed=/dev/null
mvsyms="${YOHANE_CHROOT_STAGE4%.tar.zst}.libmvec-syms"
[ -e "$mvsyms" ] || mvsyms=/dev/null
YOHANE_LIBMVEC_SYMS="$mvsyms" "$HOME/aqours/tools/elfgate" "$allowed" "$out"/*.deb > gate.log 2>&1 \
  && echo "elfgate: ok" || { echo "elfgate: REFUSED"; tail -20 gate.log; exit 1; }
ls -la "$out"/*.deb
