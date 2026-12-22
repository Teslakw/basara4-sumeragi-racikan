# 5 Cheat GoldHEN (CUSA01159 update 01.02)

Sumber data: GoldHEN Cheat Repository (`CUSA01159_01.02.json`, author Q8Despair). Launcher Timotius/Razz menerapkannya saat runtime lewat `out\patches.bin` (format `G3PATCH2`) — `eboot.bin` tidak diubah.

Di `config/launcher.json`:

```json
"cheats": ["gold", "special_coin", "growth_points", "weapon_points", "weapon_rank_points"]
```

| ID | Nama GoldHEN | Efek | Nilai di code cave |
|---|---|---|---|
| `gold` | Gold Won't Decrease | Uang (Ryo) tidak berkurang | `mov eax, 0x9999999` |
| `special_coin` | Special coin x99999 in battle | Koin spesial (Jackpot Coin) di-set 999.999 | `mov [rdi+0x2e8], 0xf423f` |
| `growth_points` | Growth points won't decrease x10 | Poin growth (untuk level) tidak berkurang | `mov eax, 0x9999999` |
| `weapon_points` | Weapon points won't decrease x10 | Poin upgrade senjata tidak berkurang | `mov eax, 0x99999` |
| `weapon_rank_points` | Weapon rank points won't decrease | Poin rank senjata tidak berkurang | `mov eax, 0x99` |

## Lokasi patch (offset file `eboot.bin` 01.02)

| Cheat | Hook (byte asli) | Cave |
|---|---|---|
| `gold` | `0x533861` (`mov [rax+0xdc], ecx`) | `0x106dc00` |
| `special_coin` | `0x62080` (`lock add [rdi+0x2e8], esi`) | `0x106dc20` |
| `growth_points` | `0x50c6a4` (`sub [r13+0x6b4], eax`) | `0x106dc40` |
| `weapon_points` | `0x56ad96` (`mov [rcx+0xe4], eax`) | `0x106dc60` |
| `weapon_rank_points` | `0x568471` (`mov [rax+0xe8], edx`) | `0x106dc80` |

Dengan 5 cheat + patch unlimited FPS 120, launcher menulis **12 writes / 99 byte** (`Patches: 12 writes, 99 bytes applied`).

## Jangan pakai MOD eboot

`EBOOT.rar` dari Otaku Android berisi `ORI EBOOT\eboot.bin` (identik dengan eboot 01.02 asli, SHA-256 `9126AC44…CB1FD7`) dan `MOD EBOOT\eboot.bin` yang sudah ditambal 5 cheat yang sama secara permanen (17 titik, 81 byte beda). Kalau `eboot.bin` ditimpa versi MOD:

- hook/byte asli yang dicari launcher untuk cheat sudah hilang → patch launcher gagal/bentrok;
- tidak ada manfaat tambahan dibanding 5 cheat runtime yang sudah aktif.

## Efek samping & tips

- Cheat tidak menaikkan level otomatis; level tetap dinaikkan manual di `Persiapan → Upgrade` (Q = +10 level).
- Setelah satu battle, nilai uang/poin besar tersimpan ke save (`BSR4_SUMERAGI.DAT`); tetap backup save.
- Untuk mematikan cheat, kosongkan daftar `"cheats"` di `launcher.json` atau lewat tombol **Cheats** di launcher.
