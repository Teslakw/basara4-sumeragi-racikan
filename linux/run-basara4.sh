#!/usr/bin/env bash
# Prepare and start the native Linux core of Sengoku Basara 4 Sumeragi.
#
# Required env:
#   GAME_DIR   folder berisi dump game (eboot.bin 01.02, sce_sys, nativePS4, sce_module)
# Optional env:
#   PORT_ROOT  checkout/build upstream Razz (default: $HOME/games/basara4-native-pc)
#   USER_DIR   folder user  (default: $PORT_ROOT/user)
#   DLC_DIR    folder DLC hasil extract (default: $PORT_ROOT/DLC)
#   OUT_DIR    folder out   (default: $PORT_ROOT/out)
#   PYTHON     python3 (default: python3)
#   CHEATS     default: gold,special_coin,growth_points,weapon_points,weapon_rank_points
#              isi "" untuk tanpa cheat
#   FPS_LIMIT  120 (patch unlimited FPS) atau 60 (tanpa patch FPS)
set -euo pipefail

REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PORT_ROOT="${PORT_ROOT:-$HOME/games/basara4-native-pc}"
GAME_DIR="${GAME_DIR:-$PORT_ROOT/game}"
USER_DIR="${USER_DIR:-$PORT_ROOT/user}"
DLC_DIR="${DLC_DIR:-$PORT_ROOT/DLC}"
OUT_DIR="${OUT_DIR:-$PORT_ROOT/out}"
PY="${PYTHON:-python3}"
CORE="$OUT_DIR/spartanport-probe"
CHEATS="${CHEATS-gold,special_coin,growth_points,weapon_points,weapon_rank_points}"
FPS_LIMIT="${FPS_LIMIT:-120}"

[[ -x "$CORE" ]] || { echo "Core belum dibangun: $CORE (jalankan: bash linux/setup-native.sh)" >&2; exit 1; }
[[ -f "$GAME_DIR/eboot.bin" ]] || { echo "GAME_DIR tidak valid: $GAME_DIR" >&2; exit 1; }
for s in prepare.py link_libc.py link_modules.py content_profile.py isa_rewrite.py; do
    [[ -f "$PORT_ROOT/scripts/$s" ]] || { echo "Script tidak ditemukan: $PORT_ROOT/scripts/$s" >&2; exit 1; }
done

mkdir -p "$OUT_DIR" "$USER_DIR"

run() { echo "+ $*"; "$@"; }

# Prepare the image and runtime tables (same order as the Windows launcher pipeline).
if [[ ! -f "$OUT_DIR/boot-linked.bin" || ! -f "$OUT_DIR/eboot.elf" \
      || "$GAME_DIR/eboot.bin" -nt "$OUT_DIR/boot-linked.bin" ]]; then
    run "$PY" "$PORT_ROOT/scripts/prepare.py" "$GAME_DIR" --out "$OUT_DIR"
    run "$PY" "$PORT_ROOT/scripts/link_libc.py" "$GAME_DIR" --out "$OUT_DIR"
    run "$PY" "$PORT_ROOT/scripts/link_modules.py" "$GAME_DIR" --out "$OUT_DIR"
    run "$PY" "$PORT_ROOT/scripts/isa_rewrite.py" "$OUT_DIR" --out "$OUT_DIR"
else
    echo "Prepared image is up to date ($OUT_DIR)"
fi

# Refresh AppContent metadata every run (DLC can change).
run "$PY" "$PORT_ROOT/scripts/content_profile.py" "$GAME_DIR" --out "$OUT_DIR" --sku full --dlc-dir "$DLC_DIR"

ARGS=( "$OUT_DIR/boot-linked.bin"
       --content-profile "$OUT_DIR/content.bin"
       --app0 "$GAME_DIR"
       --user "$USER_DIR"
       --dlc-dir "$DLC_DIR"
       --no-game-hooks )
[[ -f "$OUT_DIR/isa-rewrite.bin" ]] && ARGS+=( --isa-rewrite "$OUT_DIR/isa-rewrite.bin" )

# Build optional patches.bin (cheats + unlimited FPS) with the port's own patch builder.
if [[ "$CHEATS" != "" || "$FPS_LIMIT" != "60" ]]; then
    if "$PY" "$REPO_ROOT/tools/build_patches.py" \
        --port "$PORT_ROOT" --game "$GAME_DIR" \
        --elf "$OUT_DIR/eboot.elf" --out "$OUT_DIR/patches.bin" \
        --fps "$FPS_LIMIT" --cheats "$CHEATS"; then
        ARGS+=( --patches "$OUT_DIR/patches.bin" )
    else
        echo "Peringatan: gagal membuat patches.bin; lanjut tanpa patch." >&2
    fi
fi

echo "Running: $CORE ${ARGS[*]}"
cd "$USER_DIR"
exec "$CORE" "${ARGS[@]}" > "$USER_DIR/last_run.log" 2>&1
