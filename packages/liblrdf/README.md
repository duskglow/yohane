Source: liblrdf
Applies-To: 0.6.1-4
Kind: dependency trim
Status: active

# liblrdf

## Without licensecheck (2026-12-17)

`licensecheck` is a build dependency, but debian/rules never runs it, and it pulls in several Perl XS modules Yohane
doesn't build yet. `drop-build-deps` removes it. Media batch (GStreamer's LADSPA RDF support). The version is
`0.6.1-4+1yohane1` (decision 41).
