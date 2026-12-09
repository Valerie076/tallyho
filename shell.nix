{ pkgs ? import <nixpkgs> {} }:
pkgs.mkShell {
  packages = [ pkgs.python3 pkgs.uv ];
  LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath (with pkgs; [
    stdenv.cc.cc.lib
    libGL
    libxkbcommon
    fontconfig
    freetype
    glib
    zlib
    zstd
    dbus
    wayland
    libx11
    libxcb
    xcb-util-cursor
    libxcb-image
    libxcb-keysyms
    libxcb-render-util
    libxcb-wm
    libxcb-util
  ]);

  shellHook = ''
    source .venv/bin/activate
  '';
}

# Enter `nix-shell` then `source .venv/bin/activate` then `python -m tallyho.main`