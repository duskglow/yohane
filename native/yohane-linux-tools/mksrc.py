#!/usr/bin/python3 -I
"""mksrc.py SRCDIR VERSION: turn an unpacked Debian linux source tree (dpkg-source -x) into Yohane's
yohane-linux-tools source, in place. Only debian/control, debian/changelog and debian/rules.gen change:

- Source: yohane-linux-tools, maintained by Yohane;
- only the tools Yohane builds stay: linux-perf, bpftool, linux-cpupower, libcpupower1, libcpupower-dev, usbip and
  rtla (Debian's rules build a package only if debian/control lists it);
- gcc-multilib leaves Build-Depends: perf uses it only for the optional 32-bit perf-read-vdso32 helper and skips that
  helper without a 32-bit compiler; Yohane's gcc is built without biarch.

debian/control.md5sum covers the templates, debian/bin/gencontrol.py and debian/build/version-info (the changelog's
Source, Version and Distribution), not debian/control; its version-info line is updated to ours, so Debian's rules
don't regenerate control.

debian/rules.gen (generated with control; also kept by the md5sum) loses its installer-test prerequisites: unlike
every other target there, installer-test is not wrapped in if_package and names the installer udebs to dh, which
stops on packages control no longer lists. Debian keeps them in control and drops them by profile; Yohane builds no
udebs. Everything else (Debian's patches, rules, rules.real, rules.d) is Debian's, unchanged."""
import hashlib, re, sys, time

src, version = sys.argv[1], sys.argv[2]
KEEP = ["linux-perf", "bpftool", "linux-cpupower", "libcpupower1", "libcpupower-dev", "usbip", "rtla"]
p = f"{src}/debian/control"
paras = open(p).read().rstrip("\n").split("\n\n")
head, out = paras[0], []
assert head.startswith("Source: linux\n"), head[:40]
head = head.replace("Source: linux\n", "Source: yohane-linux-tools\n", 1)
head = re.sub(r"^Maintainer: .*$", "Maintainer: Yohane Linux Maintainers <aqours@koiren.ai>", head, flags=re.M)
head = re.sub(r"^Uploaders:.*(\n .*)*\n", "", head, flags=re.M)
head = re.sub(r"^Vcs-[A-Za-z]+:.*\n", "", head, flags=re.M)
head, n = re.subn(r",\s*gcc-multilib \[[^\]]*\] <!cross>", "", head)
assert n == 1, ("gcc-multilib", n)
out.append(head)
seen = []
for para in paras[1:]:
    m = re.search(r"^Package: (\S+)$", para, re.M)
    if m and m.group(1) in KEEP:
        out.append(para)
        seen.append(m.group(1))
assert sorted(seen) == sorted(KEEP), seen
open(p, "w").write("\n\n".join(out) + "\n")

c = f"{src}/debian/changelog"
old = open(c).read()
debver = re.match(r"linux \(([^)]+)\)", old).group(1)
date = time.strftime("%a, %d %b %Y %H:%M:%S +0000", time.gmtime())
entry = (f"yohane-linux-tools ({version}) snowhalation; urgency=medium\n\n"
         f"  * Yohane's tools-only build of Debian's linux {debver}: linux-perf,\n"
         "    bpftool, linux-cpupower (with libcpupower), usbip and rtla, on libniji.\n"
         "    The kernel and its headers stay Debian's (imported). Built without\n"
         "    gcc-multilib (no 32-bit perf-read-vdso32 helper).\n\n"
         f" -- Yohane Linux Maintainers <aqours@koiren.ai>  {date}\n\n")
open(c, "w").write(entry + old)

# debian/control.md5sum also covers debian/build/version-info (Source, Version and Distribution from the
# changelog); record ours, or Debian's rules regenerate debian/control from the templates (and stop on purpose).
vi = f"Source: yohane-linux-tools\nVersion: {version}\nDistribution: snowhalation\n".encode()
m = f"{src}/debian/control.md5sum"
lines = open(m).read().split("\n")
n = 0
for i, l in enumerate(lines):
    if l.endswith("  debian/build/version-info"):
        lines[i] = hashlib.md5(vi).hexdigest() + "  debian/build/version-info"
        n += 1
assert n == 1, ("version-info", n)
open(m, "w").write("\n".join(lines))
g = f"{src}/debian/rules.gen"
gen, n = re.subn(r" (?:binary-arch|build-arch|setup)_\S+_installer-test(?=[ \n])", "", open(g).read())
assert n > 0, ("installer-test", n)
assert not re.search(r"^[^\t#][^:\n]*:[^\n]*_installer-test", gen, re.M), "installer-test still a prerequisite"
open(g, "w").write(gen)

print("ok", debver, "->", version, "packages:", " ".join(KEEP), f"(rules.gen: {n} installer-test prerequisites dropped)")
