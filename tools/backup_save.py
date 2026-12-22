#!/usr/bin/env python3
"""Copy a port's savedata folder to user/save_backups/<timestamp>[-label]/savedata.

Close the game first so the save is not being written.

Usage:
    python tools/backup_save.py --user C:\\Games\\Basara4PC-ID\\user
    python tools/backup_save.py --user ~/games/basara4-native-pc/user --label before-new-save
"""
import argparse
import datetime
import shutil
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--user", required=True, help="folder user milik port")
    ap.add_argument("--label", default="", help="label opsional untuk nama backup")
    args = ap.parse_args()

    user = Path(args.user).expanduser().resolve()
    src = user / "savedata"
    if not src.is_dir():
        raise SystemExit(f"savedata not found: {src}")
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    name = f"{stamp}-{args.label}" if args.label else stamp
    dst = user / "save_backups" / name / "savedata"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst)
    files = [p for p in dst.rglob("*") if p.is_file()]
    print(f"backup: {dst}")
    print(f"files : {len(files)}, bytes: {sum(p.stat().st_size for p in files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
