#!/usr/bin/env bash
# Clone and build the native Linux core from upstream Razz.
# Needs: git, GCC/Clang, pkg-config, Vulkan loader+headers, SDL3, FFmpeg (libav*),
# CMake, Ninja. Nix/NixOS users can rely on upstream shell.nix (build.sh re-enters it).
set -euo pipefail

SRC="${1:-${SRC:-$HOME/games/basara4-native-pc}}"
if [[ ! -d "$SRC/.git" ]]; then
    mkdir -p "$(dirname "$SRC")"
    git clone --depth 1 https://github.com/razzconnect/basara4-native-pc.git "$SRC"
fi
cd "$SRC"
bash build.sh
test -x out/spartanport-probe
echo "OK: built $SRC/out/spartanport-probe"
echo "Next: PORT_ROOT=\"$SRC\" GAME_DIR=/path/to/game DLC_DIR=/path/to/DLC bash linux/run-basara4.sh"
