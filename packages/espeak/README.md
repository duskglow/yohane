Source: espeak
Applies-To: 1.48.15+dfsg-3
Kind: build-fix
Status: active

# espeak

`override_dh_installdocs` unconditionally runs `sed` on `debian/espeak/usr/share/doc/espeak/docs/*.html`,
which are not installed under `nodoc`. `0001-honour-nodoc.patch` guards that `sed` under `nodoc`.
