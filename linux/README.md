# Linux (native core)

Status: **eksperimental**. Core Linux dibangun dari source upstream Razz (`bash build.sh`
memang punya jalur GCC/Clang untuk Linux), tetapi launcher GUI dan fork terjemahan
Indonesia hanya untuk Windows. Script di folder ini belum diuji di mesin Linux oleh penulis.

## 1. Dependensi build

Butuh `git`, GCC/Clang, `pkg-config`, CMake, Ninja, serta paket development untuk:

- Vulkan loader + headers
- SDL3
- FFmpeg (`libavcodec`, `libavutil`, `libswscale`)

Di Nix/NixOS, `build.sh` otomatis masuk ke `shell.nix` upstream. Di Arch/Ubuntu/Debian,
install paket dev yang sesuai (nama paket berbeda per distro; cek `pkg-config --exists vulkan sdl3`).

## 2. Build

```bash
bash linux/setup-native.sh
# default checkout: ~/games/basara4-native-pc
# hasil: ~/games/basara4-native-pc/out/spartanport-probe
```

Atau manual:

```bash
git clone --depth 1 https://github.com/razzconnect/basara4-native-pc.git ~/games/basara4-native-pc
cd ~/games/basara4-native-pc
bash build.sh
```

## 3. Jalankan

Siapkan dump game + update 01.02 (punyamu sendiri) dan opsional DLC hasil extract:

```bash
# contoh struktur
# ~/games/basara4-native-pc/game/     <- dump game (eboot.bin 01.02, sce_sys, nativePS4, sce_module)
# ~/games/basara4-native-pc/DLC/      <- 56 folder DLC (lihat docs/DLC.md)
mkdir -p ~/games/basara4-native-pc/user
cp config/basara4.ini ~/games/basara4-native-pc/user/basara4.ini

GAME_DIR="$HOME/games/basara4-native-pc/game" \
DLC_DIR="$HOME/games/basara4-native-pc/DLC" \
bash linux/run-basara4.sh
```

Yang dilakukan `run-basara4.sh`:

1. `prepare.py` → `link_libc.py` → `link_modules.py` → `isa_rewrite.py`
2. `content_profile.py --sku full --dlc-dir DLC_DIR`
3. `tools/build_patches.py` → `out/patches.bin` (5 cheat + unlimited FPS 120; atur `CHEATS=""` / `FPS_LIMIT=60` untuk mematikan)
4. Menjalankan `out/spartanport-probe out/boot-linked.bin ... --content-profile out/content.bin --app0 GAME_DIR --user USER_DIR --dlc-dir DLC_DIR --no-game-hooks --isa-rewrite out/isa-rewrite.bin --patches out/patches.bin`

Log ada di `$USER_DIR/last_run.log`.

## Catatan

- **DLC**: extract PKG di Windows memakai `tools/extract_dlc.py`, lalu salin folder `DLC/` ke Linux.
  Di Linux bisa juga memakai `PkgTool.Core-linux-x64-0.2.231.zip` dari rilis LibOrbisPkg
  (jalankan `tools/extract_dlc.py --pkgtool /path/ke/PkgTool`). Layout folder harus sama:
  `DLC/<label>/sce_sys/param.sfo` + file `.dlcp` di root folder.
- **Terjemahan Indonesia (fork Timotius)** memakai VFS mount dari launcher Windows; tidak dibawa
  oleh runner Linux ini. Core Linux memakai isi dump apa adanya.
- **Wine** untuk menjalankan build Windows belum berhasil menurut issue upstream #19
  (`basara4-core.exe` keluar kode 3 setelah inisialisasi Vulkan). Gunakan build native Linux.
- Jika `script` belum executable: `chmod +x linux/*.sh`.
