Source: gtk+2.0
Applies-To: 2.24.33-7
Kind: build-profile
Status: tests restored 2026-12-13; still patched (revision 3)

# gtk+2.0

The GTK 2 toolkit. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12), for graphviz.

**The loop.** gtk+2.0's tests build-depend on `xvfb`, from xorg-server, which needs mesa and the X stack this batch
is still building. Same loop as libglvnd, libepoxy and at-spi2-core.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). Only the tests are skipped; the packages are the
same.

**Restore** once xorg-server (`xvfb`) is in the archive: remove `build-profiles`, bump `rebuild` (same-version
rebuild, `+0yohaneN`), and rebuild with the tests.

## drop-build-deps: `docbook-utils`

**Problem.** `docbook-utils` depends on `jadetex`, which pulls in all of TeX Live, and Yohane hasn't built TeX Live
(`texlive-bin`) yet.

**Why it can go.** gtk+2.0's `configure.ac` uses `docbook-utils` (`db2html`, `db2pdf`) only for the GTK FAQ and
tutorial (`HAVE_DOCBOOK`, optional). Those go only into `libgtk2.0-doc` (`Architecture: all`), which Yohane imports
rather than builds. The man pages come from `xsltproc` with `docbook-xml` and `docbook-xsl`, which stay. The
architecture-dependent packages are the same.

**Version.** Patched, so `2.24.33-7+1yohane1` (decision 41). Checked with `dpkg --compare-versions`: above
`2.24.33-7` and any `+0yohaneN`, below `2.24.33-8`, `2.24.33-7.1` and `2.24.33-7+deb13u1`. This stays patched, so a
later same-version rebuild bumps `+1yohaneN`.

## 0001: `libgtk2.0-doc` is built only without `nodoc` (revision 2)

**Problem.** With the patched source at `+1yohane1`, `libgtk2.0-common` (`Architecture: all`) can't come from Debian:
its source would be the unpatched `2.24.33-7`, and the release can hold only one version of a source. So Yohane
builds the `Architecture: all` packages too, in the indep stage. That build failed at `dh_install`: `libgtk2.0-doc`
needs the FAQ and tutorial, which need the dropped `docbook-utils`.

**Change.** `0001-control-doc-package-nodoc.patch` marks `libgtk2.0-doc` `<!nodoc>`. Yohane builds with `nodoc`, so
the indep build produces `libgtk2.0-common` and leaves the doc package out, like the other `-doc` packages Yohane
doesn't ship.

**Version.** The source changed, so `revision` is 2: `2.24.33-7+1yohane2`. Checked with `dpkg --compare-versions`:
above `+1yohane1`, below `2.24.33-8`, `2.24.33-7.1` and `2.24.33-7+deb13u1`. `+1yohane1` was never published.

## Tests restored (2026-12-13)

`xvfb` is in the archive now, so `build-profiles` (`nocheck`) is removed and the package builds with its tests again.
The source is still patched (see above), and changed, so `revision` is 3: `+1yohane3`, checked with
`dpkg --compare-versions`.
