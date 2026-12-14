Source: libsigc++-3.0
Applies-To: 3.6.0-2
Kind: build fix
Status: 0001 active (batch 7, decision 45)

# libsigc++-3.0

The rules build the Doxygen documentation unconditionally, although `doxygen` is a `<!nodoc>` build
dependency, so the build fails under the nodoc profile Yohane uses during the bootstrap. 0001 asks meson
for the documentation only without nodoc. The libraries are unchanged. Drop 0001 when the bootstrap
profiles end, or keep it: it only fixes the profile.
