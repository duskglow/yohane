Source: glibmm2.68
Applies-To: 2.84.0-1
Kind: build fix
Status: 0001, 0002 active (batch 7, decision 45)

# glibmm2.68

The rules build the Doxygen documentation unconditionally, although `doxygen` is a `<!nodoc>` build
dependency, so the build fails under the nodoc profile Yohane uses during the bootstrap. 0001 asks meson
for the documentation only without nodoc. The libraries are unchanged. Drop 0001 when the bootstrap
profiles end, or keep it: it only fixes the profile.

0002: `libxml-parser-perl` is a `<!nodoc>` build dependency, but gmmproc, which generates the C++ sources
in maintainer mode, needs XML::Parser either way. 0002 drops the profile from it.
