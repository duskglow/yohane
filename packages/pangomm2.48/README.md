Source: pangomm2.48
Applies-To: 2.56.1-1
Kind: build fix
Status: 0001 active (batch 7, decision 45)

# pangomm2.48

The rules build the Doxygen documentation unconditionally, although `doxygen` is a `<!nodoc>` build
dependency, so the build fails under the nodoc profile Yohane uses during the bootstrap. 0001 asks meson
for the documentation only without nodoc. The libraries are unchanged. Drop 0001 when the bootstrap
profiles end, or keep it: it only fixes the profile.
