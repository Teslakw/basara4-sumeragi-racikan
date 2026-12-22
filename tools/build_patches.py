#!/usr/bin/env python3
"""Build out/patches.bin (GoldHEN cheats + unlimited FPS patch) from the CLI.

The Windows launcher does this automatically from launcher.json. This helper exists for
the native Linux runner (linux/run-basara4.sh) or manual use.

It imports basara4_patches.py / basara4_cheats.py from <port>/launcher, so it works with
either the Razz upstream repo layout or the Timotius fork.

Usage:
    python tools/build_patches.py --port ~/games/basara4-native-pc --game ~/games/basara4-native-pc/game
    python tools/build_patches.py --port ... --game ... --fps 120 --cheats gold,special_coin
    python tools/build_patches.py --port ... --game ... --fps 60 --cheats ""
"""
import argparse
import sys
from pathlib import Path

DEFAULT_CHEATS = "gold,special_coin,growth_points,weapon_points,weapon_rank_points"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", default=".", help="folder port (berisi launcher/basara4_patches.py)")
    ap.add_argument("--game", required=True, help="folder game dump (berisi sce_sys/param.sfo)")
    ap.add_argument("--elf", default=None, help="default: <port>/out/eboot.elf")
    ap.add_argument("--out", default=None, help="default: <port>/out/patches.bin")
    ap.add_argument("--fps", type=int, default=120, help="120 = patch unlimited FPS; 60 = tanpa patch FPS")
    ap.add_argument("--cheats", default=DEFAULT_CHEATS, help="daftar cheat dipisah koma; kosong = tanpa cheat")
    ap.add_argument("--resolution", default="native", help="native atau resolusi lain yang didukung launcher")
    args = ap.parse_args()

    port = Path(args.port).resolve()
    launcher = port / "launcher"
    if not (launcher / "basara4_patches.py").is_file():
        raise SystemExit(f"basara4_patches.py not found under {launcher}")
    sys.path.insert(0, str(launcher))
    import basara4_cheats
    import basara4_patches

    game = Path(args.game).resolve()
    elf = Path(args.elf).resolve() if args.elf else port / "out" / "eboot.elf"
    out = Path(args.out).resolve() if args.out else port / "out" / "patches.bin"
    if not elf.is_file():
        raise SystemExit(f"eboot.elf not found: {elf} (run scripts/prepare.py first)")

    cheats = [c.strip() for c in args.cheats.split(",") if c.strip()]
    version = basara4_cheats.game_version(game) if cheats else None
    writes, notes = basara4_patches.build(
        elf,
        out,
        args.fps != 60,
        cheats=cheats,
        game_version=version,
        resolution=None if args.resolution == "native" else args.resolution,
    )
    print(f"Patches: {out} ({len(writes)} writes, {sum(len(b) for _, b in writes)} bytes)")
    print("Notes  :", ", ".join(notes) if notes else "none")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
