# mpd

## Enable `pid_file` for sysvinit (`0001-sysvinit-pid-file.patch`)

Debian's `debian/mpd.conf` comments out `pid_file "/run/mpd/pid"` assuming
systemd, while `debian/mpd.init.d` requires `pid_file` to be set in
`/etc/mpd.conf` and fails package installation (`postinst`) under sysvinit.
Uncommenting `pid_file "/run/mpd/pid"` lets `mpd` install and start cleanly
under Yohane's sysvinit.
