#!/bin/bash
# build.sh LINUXVERSION YOHANEVERSION: make the yohane-linux-tools source from Debian's verified linux source
# (tools/getsource, then mksrc.py) and build it in the stage 4 root, arch-dependent, with Debian's tools-only build
# profiles; then gate the binaries (tools/elfgate) as buildone does. On a build host (~/aqours/env), through the
# host's slots queue. Output in ~/aqours/out/native/yohane-linux-tools.
set -eu
. ~/aqours/env
LV=$1 YV=$2
UP=${LV%-*}
R=~/aqours/repo
git -C $R pull -q --ff-only
out=$HOME/aqours/out/native/yohane-linux-tools
rm -rf "$out"; mkdir -p "$out/dl"; cd "$out"
dsc=$(python3 -I $R/tools/getsource linux "$LV" "$out/dl")
echo "debian source: $dsc"
dpkg-source -x "$dsc" src > dpkg-source-x.log 2>&1
python3 -I $R/native/yohane-linux-tools/mksrc.py src "$YV"
cp "dl/linux_$UP.orig.tar.xz" "yohane-linux-tools_$UP.orig.tar.xz"
dpkg-source -b src > dpkg-source.log 2>&1 || { tail -20 dpkg-source.log; exit 1; }
ydsc=$(ls "$out"/yohane-linux-tools_*.dsc)
echo "dsc: $ydsc"
rm -rf src
export SLOT_PIN_BIN=/bin/true
set +e
SLOT_MAX_MIN=180 SLOT_SIZE=L "$HOME/bin/slots" 4 "yohane:native:yohane-linux-tools" \
  timeout --kill-after=5m 4h \
  sbuild --chroot="$YOHANE_CHROOT_STAGE4" --dist=excalibur --arch-any --no-arch-all \
    --profiles=nobiarch,nodoc,pkg.linux.nokernel,pkg.linux.nometa,pkg.linux.nosource,pkg.linux.nokerneldbg \
    --extra-repository="deb $YOHANE_ARCHIVE/stage4 stage4 main" \
    --extra-repository="deb $YOHANE_ARCHIVE imported main" \
    --chroot-setup-commands="printf 'Package: *\\nPin: release n=stage4\\nPin-Priority: 100\\n' > /etc/apt/preferences.d/yohane-stage4" \
    "$ydsc" > sbuild.out 2>&1
rc=$?
set -e
echo "sbuild rc=$rc"
[ $rc = 0 ] || exit 1
allowed="${YOHANE_CHROOT_STAGE4%.tar.zst}.allowed-2.4x"
mvsyms="${YOHANE_CHROOT_STAGE4%.tar.zst}.libmvec-syms"
YOHANE_LIBMVEC_SYMS="$mvsyms" "$HOME/aqours/tools/elfgate" "$allowed" "$out"/*.deb > gate.log 2>&1 \
  && echo "elfgate: ok" || { echo "elfgate: REFUSED"; tail -20 gate.log; exit 1; }
ls "$out"/*.deb
