# /etc/profile.d/yohane-install.sh (installer medium only): start the installer at root's console login.
# yohane-install removes this file from the installed system.
if grep -qw 'boot=live' /proc/cmdline 2>/dev/null && [ "$(id -u)" = 0 ] && [ -z "${YOHANE_INSTALLER:-}" ]; then
  case "$(tty)" in
    /dev/tty1|/dev/ttyS0|/dev/console)
      export YOHANE_INSTALLER=1
      if mkdir /run/yohane-install.lock 2>/dev/null; then
        /usr/sbin/yohane-install
        rmdir /run/yohane-install.lock
        echo "The installer has exited. Run yohane-install to start it again."
      else
        echo "The installer is already running on another console. This is a shell."
      fi
      ;;
  esac
fi
