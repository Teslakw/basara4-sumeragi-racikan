#!/usr/bin/env python3
"""Extract PS4 DLC PKG files for CUSA01159 into the folder layout used by the PC port.

Requires LibOrbisPkg's PkgTool (Windows .exe, or a wrapper that runs it).

The port expects:
    DLC/<16-char entitlement label>/sce_sys/param.sfo
    DLC/<16-char entitlement label>/sce_sys/icon0.png
    DLC/<16-char entitlement label>/<content>.dlcp      <- at folder root, NOT in uroot/

The game opens /addcontN/<file>.dlcp. If the .dlcp is placed inside uroot/ the game
shows the costume in menus but freezes when it tries to load the asset.

Usage:
    python tools/extract_dlc.py --pkgs D:\\PKG_DLC --out C:\\Games\\Basara4PC-ID\\DLC
    python tools/extract_dlc.py --pkgs one_file.pkg --out D:\\DLC --pkgtool C:\\Tools\\PkgTool.exe
"""
import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

TITLE_ID = "CUSA01159"
PASSCODE = "0" * 32
LABEL_RE = re.compile(r"_00-([A-Za-z0-9_]{16})-A0000", re.I)


def parse_sfo(data: bytes) -> dict:
    if len(data) < 20:
        raise ValueError("param.sfo is truncated")
    magic, _version, keys, values, count = struct.unpack_from("<4sIIII", data)
    if magic != b"\0PSF":
        raise ValueError("not a param.sfo")
    if count > 4096 or not (20 + count * 16 <= keys <= values <= len(data)):
        raise ValueError("invalid param.sfo offsets")
    out = {}
    for i in range(count):
        key_at, _fmt, length, _maxlen, value_at = struct.unpack_from("<HHIII", data, 20 + i * 16)
        kstart = keys + key_at
        kend = data.find(b"\0", kstart, values)
        vstart = values + value_at
        if kend < 0 or vstart + length > len(data):
            raise ValueError("invalid param.sfo entry")
        key = data[kstart:kend].decode("utf-8", "replace")
        val = data[vstart:vstart + length].split(b"\0", 1)[0].decode("utf-8", "replace")
        out[key] = val
    return out


def label_from_sfo(values: dict) -> str:
    content = values.get("CONTENT_ID", "")
    if "_00-" in content:
        return content.split("_00-", 1)[1][:16]
    return ""


def find_pkgtool(explicit: str | None) -> str:
    candidates = []
    if explicit:
        candidates.append(explicit)
    if os.environ.get("PKGTOOL"):
        candidates.append(os.environ["PKGTOOL"])
    found = shutil.which("PkgTool.exe")
    if found:
        candidates.append(found)
    tmp = os.environ.get("TEMP") or os.environ.get("TMP")
    if tmp:
        candidates.append(str(Path(tmp) / "pkgtool" / "PkgTool" / "PkgTool.exe"))
    for c in candidates:
        if c and Path(c).is_file():
            return str(Path(c).resolve())
    raise SystemExit(
        "PkgTool.exe not found. Download LibOrbisPkg and pass --pkgtool <path>, "
        "or set the PKGTOOL environment variable."
    )


def extract_one(pkg: Path, out_root: Path, pkgtool: str, passcode: str, keep_gp4: bool) -> str:
    m = LABEL_RE.search(pkg.name)
    name_label = m.group(1).upper() if m else ""
    tmp = Path(tempfile.mkdtemp(prefix="b4dlc_"))
    try:
        cmd = [pkgtool, "pkg_makegp4", "--passcode", passcode, str(pkg), str(tmp)]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        sfo = tmp / "sce_sys" / "param.sfo"
        if res.returncode != 0 or not sfo.is_file():
            tail = (res.stdout or "").strip().splitlines()[-5:]
            raise RuntimeError(
                f"PkgTool failed for {pkg.name} (exit {res.returncode}). "
                + (" | ".join(tail) if tail else "")
            )
        values = parse_sfo(sfo.read_bytes())
        title_id = values.get("TITLE_ID", "")
        category = values.get("CATEGORY", "")
        content_id = values.get("CONTENT_ID", "")
        if title_id != TITLE_ID:
            raise RuntimeError(f"{pkg.name}: TITLE_ID={title_id!r}, expected {TITLE_ID}")
        if category != "ac":
            raise RuntimeError(f"{pkg.name}: CATEGORY={category!r}, expected 'ac' (add-on)")
        label = label_from_sfo(values) or name_label
        if not re.fullmatch(r"[A-Za-z0-9_]{16}", label):
            raise RuntimeError(f"{pkg.name}: cannot determine 16-char label from CONTENT_ID={content_id!r}")

        target = out_root / label
        if target.exists():
            shutil.rmtree(target)
        if not keep_gp4:
            gp4 = tmp / "Project.gp4"
            if gp4.is_file():
                gp4.unlink()
        shutil.move(str(tmp), str(target))
        return label
    except Exception:
        if tmp.exists():
            shutil.rmtree(tmp, ignore_errors=True)
        raise


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pkgs", required=True, help="folder berisi .pkg DLC, atau satu file .pkg")
    ap.add_argument("--out", required=True, help="folder DLC port (mis. ...\\Basara4PC-ID\\DLC)")
    ap.add_argument("--pkgtool", default=None, help="path ke PkgTool.exe (default: cari di PATH/temp)")
    ap.add_argument("--passcode", default=PASSCODE, help="passcode 32 hex (default 32 nol)")
    ap.add_argument("--keep-gp4", action="store_true", help="biarkan Project.gp4 di folder hasil")
    args = ap.parse_args()

    src = Path(args.pkgs)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pkgtool = find_pkgtool(args.pkgtool)

    if src.is_file():
        pkgs = [src]
    elif src.is_dir():
        pkgs = sorted(src.rglob("*.pkg"))
    else:
        raise SystemExit(f"--pkgs not found: {src}")
    if not pkgs:
        raise SystemExit(f"no .pkg files found in {src}")

    print(f"PkgTool : {pkgtool}")
    print(f"Output  : {out}")
    print(f"PKGs    : {len(pkgs)}")
    ok, failed = 0, []
    for i, pkg in enumerate(pkgs, 1):
        try:
            label = extract_one(pkg, out, pkgtool, args.passcode, args.keep_gp4)
            ok += 1
            print(f"[{i:02d}/{len(pkgs)}] {label}  <-  {pkg.name}")
        except Exception as exc:
            failed.append((pkg.name, str(exc)))
            print(f"[{i:02d}/{len(pkgs)}] FAIL {pkg.name}: {exc}", file=sys.stderr)

    print(f"Done: {ok} extracted, {len(failed)} failed")
    if failed:
        print("Failures:")
        for name, err in failed:
            print(f"  - {name}: {err}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
