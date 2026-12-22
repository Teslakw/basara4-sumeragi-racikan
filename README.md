# Sengoku Basara 4 Sumeragi — Racikan PC (Windows & Linux)

Kumpulan konfigurasi, keymap, catatan, dan tool yang saya pakai untuk port PC native **Sengoku Basara 4 Sumeragi (PS4, CUSA01159)**. Repo ini **tidak berisi file game, DLC, save, atau terjemahan** — semuanya harus kamu siapkan sendiri dari dump/PKG milikmu.

## Isi repo

| Path | Isi |
|---|---|
| `config/launcher.json` | Konfigurasi launcher: borderless/fullscreen, 120 FPS, FSR1, anisotropi 4x, `kbm_coop`, bahasa Indonesia, 5 cheat GoldHEN |
| `config/basara4.ini` | Konfigurasi core: VSync, 120 FPS, anisotropi 4x, FSR1, native resolution, async shaders |
| `tools/extract_dlc.py` | Extract PKG DLC ke `DLC\<label>\` dengan layout yang benar (Windows) |
| `tools/fix_content_profile.py` | Patch false-positive DLC base game di fork Timotius + bersihkan junction palsu |
| `tools/build_patches.py` | Bangun `out\patches.bin` (cheat + FPS) dari CLI, dipakai di Linux |
| `tools/backup_save.py` | Backup folder `savedata` dengan timestamp |
| `linux/setup-native.sh` | Clone & build core native Linux dari upstream Razz |
| `linux/run-basara4.sh` | Pipeline prepare + jalankan core Linux |
| `docs/KEYMAP.md` | Kontrol keyboard/mouse + cara pakai bar biru (Stylish Gauge) |
| `docs/CHEATS.md` | Detail 5 cheat GoldHEN dan alamat patch-nya |
| `docs/DLC.md` | Daftar 56 DLC, layout folder, dan cara extract |
| `docs/SAVE-NOTES.md` | Struktur `BSR4_SUMERAGI.DAT` dan hasil bedah save |
| `LICENSE` | GPL-2.0-or-later (mengikuti upstream port) |

## Yang harus kamu siapkan sendiri

1. **Game dump PS4 CUSA01159** (base game) + **update 01.02** (`eboot.bin` 24.119.184 byte, SHA-256 `9126AC44…CB1FD7`). Base 01.00 tidak dipakai di racikan ini.
2. **Port PC**:
   - Fork Indonesia Timotius v1.1.2 (yang dipakai racikan ini): <https://github.com/aldoroku76-netizen/Basara-4-Sumeragi-nativePC-Substitle-Indonesia>
   - Upstream Razz (Windows + build Linux): <https://github.com/razzconnect/basara4-native-pc>
3. **Python 3.10+** (untuk tool di repo ini).
4. **PkgTool (LibOrbisPkg)** untuk extract game/DLC PKG: <https://github.com/maxton/LibOrbisPkg> — cukup `PkgTool.exe`.
5. **DLC PKG milikmu sendiri** (opsional, 56 paket). Tidak disertakan di repo.

## Setup Windows (ringkas)

Contoh path yang dipakai di konfigurasi: port di `C:\Games\Basara4PC-ID`, dump game di `C:\Games\Basara4PC\game`.

1. Extract port Timotius ke `C:\Games\Basara4PC-ID`.
2. Extract dump game + update 01.02 ke folder `game` (harus ada `eboot.bin`, `sce_sys\param.sfo` APP_VER `01.02`, `nativePS4`, `sce_module`).
   Kalau port dan dump beda folder, buat junction: `mklink /J "C:\Games\Basara4PC-ID\game" "C:\Games\Basara4PC\game"`.
3. Salin konfigurasi:
   ```powershell
   Copy-Item config\launcher.json  C:\Games\Basara4PC-ID\user\launcher.json -Force
   Copy-Item config\basara4.ini    C:\Games\Basara4PC-ID\user\basara4.ini   -Force
   ```
   Edit `user\launcher.json`: sesuaikan `"game"` dan `"dlc_dir"` dengan path kamu.
4. (Opsional) Extract DLC milikmu:
   ```powershell
   python tools\extract_dlc.py --pkgs "D:\PKG_DLC" --out "C:\Games\Basara4PC-ID\DLC" --pkgtool "C:\Tools\PkgTool\PkgTool.exe"
   ```
   Detail layout dan daftar 56 DLC ada di [`docs/DLC.md`](docs/DLC.md).
5. Patch false-positive DLC base game (khusus fork Timotius):
   ```powershell
   python tools\fix_content_profile.py --port "C:\Games\Basara4PC-ID"
   ```
   Tanpa ini, `scripts\content_profile.py` bisa menghitung folder `game` sebagai DLC ke-57 (`VXGAMEXPACKAGEXV`) dan memunculkan "1 DLC" palsu.
6. Jalankan launcher (`Sengoku Basara 4.exe`), cek **Manage DLC.** harus `56 DLC ready`, lalu tekan **Main**.

### Hal penting yang sudah kami temukan

- **Jangan menimpa `eboot.bin` dengan MOD eboot** (misalnya `EBOOT.rar` dari Otaku Android): isinya 5 cheat GoldHEN yang sama persis dengan yang sudah diterapkan launcher saat runtime. Kalau ditimpa, launcher gagal mencocokkan byte asli dan patch bisa bentrok. Biarkan `eboot.bin` asli 01.02.
- **Layout DLC**: satu folder per entitlement 16 karakter, isinya `sce_sys\param.sfo`, `sce_sys\icon0.png`, dan file `.dlcp` **langsung di root folder** (bukan di `uroot\`). Game membuka `/addcontN/<nama_file>.dlcp`; kalau file ditaruh di `uroot\`, game freeze saat kostum DLC dipakai.
- **Save**: file `user\savedata\1\CUSA01159\CUSA011590000\BSR4_SUMERAGI.DAT`. Selalu backup sebelum mengganti save.
- **Cheat tidak menaikkan level otomatis**: setelah battle, naikkan level di `Persiapan → Upgrade` (Q = naik 10) selama poin cukup.
- **Bar biru (Stylish Gauge)** bukan Basara/ultimate: saat penuh tekan **L1 + R1** (`Left Shift + E` di keyboard) untuk masuk **Extreme Style / Stylish Climax**. Detail di [`docs/KEYMAP.md`](docs/KEYMAP.md).

## Linux

Core native Linux bisa dibangun dari source upstream Razz (butuh GCC/Clang, `pkg-config` dengan Vulkan + SDL3 + FFmpeg, CMake, Ninja; di NixOS ada `shell.nix`):

```bash
bash linux/setup-native.sh                 # clone & build -> out/spartanport-probe
GAME_DIR=/path/ke/game PORT_ROOT="$HOME/games/basara4-native-pc" bash linux/run-basara4.sh
```

- `linux/run-basara4.sh` menjalankan pipeline `prepare.py → link_libc.py → link_modules.py → content_profile.py → isa_rewrite.py`, membangun `patches.bin` (cheat + 120 FPS), lalu menjalankan `out/spartanport-probe`.
- Launcher GUI dan fork terjemahan Indonesia (VFS mount) adalah fitur Windows. Di Linux native, core memakai game dump base + update 01.02 apa adanya (tanpa mount terjemahan).
- Menjalankan build Windows lewat **Wine** belum berhasil per laporan upstream issue #19 (core keluar kode 3 setelah inisialisasi Vulkan). Gunakan build native Linux bila memungkinkan.
- Script Linux ini belum diuji di mesin Linux oleh penulis; silakan buka issue bila ada error.

## Kredit

- **Razz** — port native PC & runtime: <https://github.com/razzconnect/basara4-native-pc> (GPL-2.0-or-later)
- **Timotius** — fork launcher + terjemahan Indonesia: <https://github.com/aldoroku76-netizen/Basara-4-Sumeragi-nativePC-Substitle-Indonesia>
- **Q8Despair / GoldHEN Cheat Repository** — data 5 cheat `CUSA01159 01.02`
- **maxton / LibOrbisPkg** — PkgTool
- Catatan riset DLC/save di repo ini berasal dari pengujian save & DLC milik penulis sendiri.

Repo ini tidak berafiliasi dengan CAPCOM. Sengoku Basara adalah merek CAPCOM.
