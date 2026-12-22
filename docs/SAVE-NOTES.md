# Catatan save `BSR4_SUMERAGI.DAT`

File tidak disertakan di repo ini (save berisi data progres pemain dan save pihak ketiga tidak untuk didistribusikan ulang).

## Lokasi

```
<port>\user\savedata\1\CUSA01159\CUSA011590000\BSR4_SUMERAGI.DAT
```

Tool backup: `python tools\backup_save.py --user "<port>\user"` (game harus ditutup dulu).

## Format

- Ukuran: **3.724.612 byte** (0x38D544)
- Plaintext, 18 chunk. Chunk mulai di `0xA0`, header chunk 16 byte: `u32 tag`, `u32 0x0C`, `u64 size`, lalu data `size` byte.
- Isinya antara lain pointer guest (`0x08012E....`) yang deterministik di port ini; jangan mengubah pointer tanpa memahami strukturnya.

| # | Offset | Tag | Size (dec) | Catatan |
|---:|---|---|---:|---|
| 0 | 0x0000A0 | 0x08F67C5B | 4 | penunjuk `0x38D384` |
| 1 | 0x0000B4 | 0x0F1598F4 | 208 | |
| 2 | 0x000194 | 0x27CB70EA | 48 | |
| 3 | 0x0001D4 | 0x48F7E8C5 | 2.941.560 | blok besar |
| 4 | 0x2CE45C | 0x7E2BD436 | 48 | progres/counter |
| 5 | 0x2CE49C | 0x811E8CFD | 72 | |
| 6 | 0x2CE4F4 | 0x90D40882 | 516.392 | |
| 7 | 0x34C62C | 0x92CCED80 | 2.672 | **uang & poin** |
| 8 | 0x34D0AC | 0xAA52F163 | 312 | |
| 9 | 0x34D1F4 | 0xB5FDC9E6 | 44.432 | data karakter/party |
| 10 | 0x357F94 | 0xBEDFBB0E | 88 | |
| 11 | 0x357FFC | 0xC5535D75 | 184 | |
| 12 | 0x3580C4 | 0xD14B3FF2 | 69.504 | |
| 13 | 0x369054 | 0xD55F2E99 | 48 | |
| 14 | 0x369094 | 0xEBFC286D | 2.112 | stat global, koin spesial di +0x838 |
| 15 | 0x3698E4 | 0xF1F990A1 | 144.624 | 44 record × 0xC44 (mulai +0x1894) |
| 16 | 0x38CDE4 | 0xF876CE83 | 96 | |
| 17 | 0x38CE54 | 0xFF83602D | 1.760 | |

## Offset penting (file, little-endian)

| Offset | Tipe | Isi |
|---|---|---|
| `0x34C654` | u64 | uang/emas (fresh 8.831; setelah battle + cheat 33.579.647) |
| `0x34C67C`, `0x34C6A4`, `0x34C6F4` | u64 | nilai 33.579.014 setelah battle (0 di fresh) |
| `0x34C744` | u32 | 34.820 → 34.831 setelah battle |
| `0x3698DC` | u64 | koin spesial (999.999 setelah battle) |
| `0x34D204` + ... | — | chunk 9 berubah 1.332 byte setelah 1 battle, 2.257 byte setelah beberapa battle |

## Temuan dari save pihak ketiga (tidak disertakan)

- Save "DLC weapons only" (Otaku Android): semua 40 panglima tampil di Pilih Panglima, tetapi level masih 1; tiap karakter hanya punya senjata awal + 1 DLC weapon (contoh Masamune 2/40: Ice Dragon + basic). Bukan full save.
- Save RGC "all character lv max" (format B4S-Android, kompatibel dengan port PC): hash `0691CB89F14F8ADF…`, 3.724.612 byte. Scan nilai: `5.495.000` (EXP maksimal) muncul **40×**, `9.999.999` muncul 173×, `9999` muncul 1.552×; saat tes: Date Masamune Lv 999, menu Ganti Kostum menampilkan kostum DLC.
- Save PS3 (BLJM61248, mis. GameFAQs) ditolak port PS4 ini — format beda.
- Save 100% PS4 lain (RothedDB dsb.) berbayar dan/atau terenkripsi PS4 (butuh Apollo Save Tool), tidak dipakai di racikan ini.
