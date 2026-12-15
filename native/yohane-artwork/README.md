# yohane-artwork

Yohane Linux's own look: the stage art and the mascot, and the settings that turn them on in the desktop image.

| Binary package | What it installs |
|---|---|
| `yohane-artwork` | GRUB theme in `/usr/share/grub/themes/yohane/`, the login background and mascot in `/usr/share/images/yohane/`, wallpapers in `/usr/share/backgrounds/yohane/` |
| `yohane-desktop-settings` | `/etc/default/grub.d/yohane-theme.cfg` (runs `update-grub`), the LightDM GTK greeter background with the login box on the stage panel, the Xfce wallpaper default |

The server image installs neither; its GRUB stays text and serial.

## Licence

**The artwork is not free software.** `art/` (the stage art and the mascot) and the wallpapers made from it are
"All rights reserved, redistribution allowed with Yohane." A system derived from Yohane Linux should drop this
package.

It still ships in `main`, as a one-off (owner decision 46): it is a core part of Yohane Linux, and a core package
must not need a non-free section turned on. This is not a precedent; other non-free software doesn't go in `main`.

Everything else here (the theme file, the settings, the scripts and `debian/`) is under the Expat (MIT) licence. The
GRUB fonts are made at build time from Comfortaa (SIL Open Font License 1.1). Comfortaa's licence reserves its name, so
the converted copies are called "Yohane Rounded". See `debian/copyright`.

## How the pieces are made

All at build time, in `debian/rules`:

- `tools/mkpill.py`: the menu's selection highlight, a near-white pill with a gold edge, cut into GRUB's 9-slice
  pieces (`select_w/c/e.png`). Given a background and a font, it also draws a mock of the menu for review.
- `grub-mkfont`: the theme's fonts, Comfortaa Bold 26 and 20 and Regular 20, named "Yohane Rounded".
- `tools/mkwall.py`: the wallpapers at 1920x1080 and 2560x1440. It draws a pink stage in the GRUB art's colours
  (bokeh, spotlights, sparkles, with a fixed seed so builds are reproducible) and puts the mascot on the right.
- `xfce/mkdesktopxml.py`: Xfce's system-wide `xfce4-desktop.xml`. xfdesktop keys the wallpaper by output name and
  has no catch-all, so it lists the names common drivers use; on an unlisted output Xfce shows its own image until
  the user picks one.

The GRUB theme places everything in percentages over the stretched 1920x1080 art, so the menu stays on the panel at
any resolution.

## Building

This is a native Yohane package (version `N`, no Devuan source). Build the `.dsc` with `dpkg-source -b`, build it
with sbuild like any other source (`Architecture: all` only), and publish it to the `imported` distribution like the
indep stage's packages.
