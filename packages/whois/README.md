Source: whois
Applies-To: 5.6.3
Kind: fix
Status: 0001 active (server tools, 2026-12-16)

# whois

The whois client, one of the server image's default tools (owner 2026-12-16).

`make_version_h.pl` reads the version from `debian/changelog` and accepts only `N.N` or `N.N.N` after stripping known
distribution suffixes (backports, binNMUs, Ubuntu). Yohane's builds add `+1yohaneN` and `+0yohaneN`, so the check
stopped the build ("Invalid version number"). 0001 strips those suffixes first; `whois -V` and the help text show
Debian's version, as upstream intends.

Drop 0001 if upstream learns to ignore arbitrary distribution suffixes.
