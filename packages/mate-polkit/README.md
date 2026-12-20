Source: mate-polkit
Applies-To: 1.26.1-4
Kind: desktop-fix
Status: 0001 active

# mate-polkit

## 0001: do not autostart in Xfce

Yohane's desktop ships `xfce-polkit` as its PolicyKit authentication agent (matching Devuan's `task-xfce-desktop`
first choice), while `xfce4` still `Recommends: mate-polkit` and Alpha 3.1 systems had `mate-polkit` installed.
Debian's `2001_mate-polkit-for-non-MATE-desktops.patch` sets `NotShowIn=GNOME;KDE;`, so when both packages are
installed both agents autostart in Xfce and `xfce-polkit` fails with
`An authentication agent already exists for the given subject`.

`0001-not-show-in-xfce.patch` changes `NotShowIn=GNOME;KDE;` to `NotShowIn=GNOME;KDE;XFCE;` in
`src/polkit-mate-authentication-agent-1.desktop.in.in`. MATE and other desktops are unaffected.

`indep-root` is `stage4` because `mate-polkit`'s GTK 3 / PolicyKit build dependencies live in `stage4`.
