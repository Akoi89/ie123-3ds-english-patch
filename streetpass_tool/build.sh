#!/bin/sh
# Build IE123_StreetPass_Tool.3dsx. Run from the devkitPro msys2 shell (DEVKITPRO and DEVKITARM set):
#   C:\devkitPro\msys2\usr\bin\bash.exe -lc "sh <this folder>/build.sh"
# The project path has spaces and non-ASCII characters, which devkitPro makefiles cannot handle,
# so this builds in a copy under /tmp and copies the .3dsx and .smdh to ./build/.
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
WORK=/tmp/ie123sp_build
rm -rf "$WORK"
mkdir -p "$WORK/source"
cp "$SRC/Makefile" "$WORK/"
cp "$SRC"/source/* "$WORK/source/"
cd "$WORK"
make
mkdir -p "$SRC/build"
cp IE123_StreetPass_Tool.3dsx IE123_StreetPass_Tool.smdh "$SRC/build/"
