Source: bluez
Applies-To: 5.82-1.1
Kind: dependency trim
Status: active

# bluez

## Without the Evolution phone book (2026-12-17)

On most architectures Debian builds bluez's OBEX phone-book access (PBAP) plugin against Evolution's address book
(`--with-phonebook=ebook`, build dependency `libebook1.2-dev`). That pulls in evolution-data-server, which Yohane
doesn't build yet. So `drop-build-deps` removes `libebook1.2-dev`, and `patches/0001-no-ebook-phonebook.patch` stops
debian/rules passing `--with-phonebook=ebook`. bluez then uses its built-in fallback phone book (`phonebook-dummy`),
as Debian already does on i386 and the other architectures it lists. Everything else in Bluetooth is unchanged: the
daemon, the tools, OBEX file transfer, and `libbluetooth3`. It's part of the task-xfce-desktop gap (owner 2026-12-17:
"packages first").

**Restore** once evolution-data-server is in the archive: remove the patch and `drop-build-deps`.
