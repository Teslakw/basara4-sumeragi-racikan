#!/usr/bin/env python3
"""Patch scripts/content_profile.py (Timotius fork) so the base game is never counted as DLC.

Symptom without this patch:
    DLC: ready to mount 戦国BASARA4 皇 (VXGAMEXPACKAGEXV, game)
    AppContent profile: ... add-ons=57 (56 DLC + base game)
    Manage DLC shows one bogus DLC/base game entry.

Cause: the fork's find_addons() walks the port's game folder and only skips a folder
literally named CUSA01159; a junction named "game" slips through. Add-on content has
CATEGORY=ac in param.sfo, while the base game has CATEGORY=gp.

The patch is idempotent and keeps a .bak copy of the original script.

Usage:
    python tools/fix_content_profile.py --port C:\\Games\\Basara4PC-ID
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

MARKER = 'values.get("CATEGORY", "") != "ac"'
TARGET = Path("scripts") / "content_profile.py"


def remove_false_positive_junction(path: Path) -> None:
    if not path.exists():
        return
    try:
        is_link = path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())
    except OSError:
        is_link = False
    if not is_link:
        print(f"skip {path}: not a symlink/junction (check manually)", file=sys.stderr)
        return
    try:
        if os.name == "nt":
            subprocess.run(["cmd", "/c", "rmdir", str(path)], check=True, stdout=subprocess.DEVNULL)
        else:
            path.unlink()
        print(f"removed stale junction: {path}")
    except Exception as exc:
        print(f"could not remove {path}: {exc}", file=sys.stderr)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", default=".", help="folder port (berisi scripts/content_profile.py)")
    args = ap.parse_args()
    port = Path(args.port).resolve()
    script = port / TARGET
    if not script.is_file():
        raise SystemExit(f"not found: {script}")

    text = script.read_text(encoding="utf-8")
    if MARKER in text:
        print("already patched: CATEGORY check present")
    else:
        pattern = re.compile(
            r'(?P<block>\n(?P<ind>[ \t]+)cand_title_id = values\.get\("TITLE_ID", ""\)\n'
            r'(?P=ind)if cand_title_id and cand_title_id != title_id:\n'
            r'(?P=ind)    dirs\.clear\(\)\n'
            r'(?P=ind)    continue\n)'
        )
        m = pattern.search(text)
        if not m:
            raise SystemExit("could not find insertion point in scripts/content_profile.py")
        ind = m.group("ind")
        addition = (
            f'\n{ind}# Only add-on content (CATEGORY=ac); base game has CATEGORY=gp.\n'
            f'{ind}if values.get("CATEGORY", "") != "ac":\n'
            f'{ind}    dirs.clear()\n'
            f'{ind}    continue\n'
        )
        text = text[:m.end()] + addition + text[m.end():]
        backup = script.with_suffix(script.suffix + ".bak")
        if not backup.exists():
            shutil.copy2(script, backup)
        script.write_text(text, encoding="utf-8")
        print(f"patched {script} (backup: {backup.name})")

    # Known stale junctions created by the unpatched script.
    remove_false_positive_junction(port / "DLC" / "VXGAMEXPACKAGEXV")
    remove_false_positive_junction(port / "user" / "dlc" / "VXGAMEXPACKAGEXV")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
