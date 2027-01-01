#!/bin/bash
# build.sh TAG [DEBVER]: fetch duskglow/modalis at TAG, vendor Rust crates and static UI bundle into
# modalis_<UP>.orig.tar.xz, build in stage 4 sbuild root against libniji, and gate with elfgate.
# Set PREBUILT_UI_DIST=/path/to/modalis-ui-dist.tar.gz if pnpm is not installed on the build host.
set -eu
. ~/aqours/env
TAG=${1:-v0.1.0}
UP=${TAG#v}
DEBVER=${2:-${UP}-1yohane1}
R=~/aqours/repo
git -C "$R" pull -q --ff-only
export PATH="$HOME/.cargo/bin:$PATH"

out=$HOME/aqours/out/native/modalis
rm -rf "$out"; mkdir -p "$out/work"; cd "$out"

git clone --depth 1 --branch "$TAG" https://github.com/duskglow/modalis.git "work/modalis-$UP"
rm -rf "work/modalis-$UP/.git"

if [ -n "${PREBUILT_UI_DIST:-}" ] && [ -f "$PREBUILT_UI_DIST" ]; then
  tar -xzf "$PREBUILT_UI_DIST" -C "work/modalis-$UP/apps/modalis/ui"
else
  pnpm --dir "work/modalis-$UP/apps/modalis/ui" install --frozen-lockfile
  pnpm --dir "work/modalis-$UP/apps/modalis/ui" run build
  rm -rf "work/modalis-$UP/apps/modalis/ui/node_modules"
fi

(
  cd "work/modalis-$UP"
  mkdir -p .cargo
  cargo update cargo-platform --precise 0.3.3
  cargo vendor --locked vendor > .cargo/config.toml
)

tar -cJf "work/modalis_${UP}.orig.tar.xz" -C work "modalis-$UP"
cp -a "$R/native/modalis/debian" "work/modalis-$UP/debian"
(cd "work/modalis-$UP" && dpkg-source -b .) > dpkg-source.log 2>&1 || { tail -30 dpkg-source.log; exit 1; }
mv work/modalis_*.orig.tar.xz work/modalis_*.dsc work/modalis_*.debian.tar.* .
rm -rf work
dsc=$(ls "$out"/modalis_*.dsc)
echo "dsc: $dsc"

export SLOT_PIN_BIN=/bin/true
set +e
SLOT_MAX_MIN=180 SLOT_SIZE=M "$HOME/bin/slots" 4 "yohane:native:modalis" \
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
