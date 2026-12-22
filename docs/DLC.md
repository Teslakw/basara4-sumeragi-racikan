# DLC — daftar 56 paket & cara pasang

Racikan ini memakai **56 DLC** untuk CUSA01159. File DLC (PKG maupun hasil extract) **tidak diikutkan** di repo; kamu harus memakai PKG DLC milikmu sendiri.

## Komposisi

| Jenis | Jumlah | Keterangan |
|---|---:|---|
| `PLCOS…` | 30 | Kostum spesial karakter (kolaborasi DMC, SFIV, RE, Monster Hunter, Tales of Zestiria, NJPW, T.M.Revolution, dll.) |
| `DLCXBGM…` | 24 | Paket BGM/musik (BASARA 1–3, T.M.Revolution, abingdon boys school, Ishikawa Chiaki, dll.) |
| `DLCXUNLOCK…` | 2 | `DLCXUNLOCKXXX000` = semua kostum kedua terbuka; `DLCXUNLOCKXXX001` = semua skill terbuka |
| **Total** | **56** | |

## Layout folder yang benar

```
C:\Games\Basara4PC-ID\DLC\
  PLCOS03703XXX006\
    cos_pl037_03.dlcp          <- file .dlcp langsung di root folder
    sce_sys\param.sfo          <- wajib, CONTENT_ID = JP0102-CUSA01159_00-PLCOS03703XXX006
    sce_sys\icon0.png
```

- Nama folder = 16 karakter entitlement label (setelah `_00-` pada `CONTENT_ID`).
- Game membuka `/addcontN/<nama_file>.dlcp` (root folder). **Jangan** taruh `.dlcp` di dalam `uroot\`: menu kostum tetap muncul tetapi game freeze saat dipilih (log: `open(/addcont50/cos_pl037_03.dlcp) -> not found`).
- Dua paket `DLCXUNLOCK…` hanya berisi `sce_sys\param.sfo` + `icon0.png` (tanpa `.dlcp`); itu normal.
- Jangan taruh folder base game (mis. `VXGAMEXPACKAGEXV` / junction `game`) di dalam `DLC`; jalankan `tools/fix_content_profile.py` untuk fork Timotius.

## Cara extract

```powershell
python tools\extract_dlc.py --pkgs "D:\PKG_DLC" --out "C:\Games\Basara4PC-ID\DLC" --pkgtool "C:\Tools\PkgTool\PkgTool.exe"
python tools\fix_content_profile.py --port "C:\Games\Basara4PC-ID"
```

`extract_dlc.py` memakai `PkgTool pkg_makegp4` per PKG, memeriksa `TITLE_ID=CUSA01159` dan `CATEGORY=ac`, lalu memindahkan hasil ke `DLC\<label>`. Di Linux bisa memakai `PkgTool.Core-linux-x64-0.2.231` dari rilis LibOrbisPkg (berikan path-nya ke `--pkgtool`).

## Daftar lengkap

| # | Entitlement | Jenis | Judul |
|---:|---|---|---|
| 1 | `DLCXBGMXXXXXX000` | BGM / lagu | 戦国BASARA　-名曲集- |
| 2 | `DLCXBGMXXXXXX001` | BGM / lagu | 戦国BASARA2　-名曲集- |
| 3 | `DLCXBGMXXXXXX002` | BGM / lagu | 戦国BASARA2　英雄外伝　-名曲集- |
| 4 | `DLCXBGMXXXXXX003` | BGM / lagu | 戦国BASARA X　-名曲集- |
| 5 | `DLCXBGMXXXXXX004` | BGM / lagu | 戦国BASARA BH＆CH　-名曲集- |
| 6 | `DLCXBGMXXXXXX005` | BGM / lagu | 戦国BASARA3　-名曲集- |
| 7 | `DLCXBGMXXXXXX006` | BGM / lagu | 戦国BASARA3　宴　-名曲集- |
| 8 | `DLCXBGMXXXXXX007` | BGM / lagu | 武将テーマ曲　～DISCO BASARA mix～ |
| 9 | `DLCXBGMXXXXXX008` | BGM / lagu | 「crosswise」　T.M.Revolution |
| 10 | `DLCXBGMXXXXXX009` | BGM / lagu | 「Naked arms」　T.M.Revolution |
| 11 | `DLCXBGMXXXXXX010` | BGM / lagu | 「SWORD SUMMIT」　T.M.Revolution |
| 12 | `DLCXBGMXXXXXX011` | BGM / lagu | 「FLAGS」　T.M.Revolution |
| 13 | `DLCXBGMXXXXXX012` | BGM / lagu | 「The party must go on」　T.M.Revolution |
| 14 | `DLCXBGMXXXXXX013` | BGM / lagu | 「UTAGE」　T.M.Revolution |
| 15 | `DLCXBGMXXXXXX014` | BGM / lagu | 「Count ZERO」　T.M.Revolution |
| 16 | `DLCXBGMXXXXXX015` | BGM / lagu | 「BLADE CHORD」　abingdon boys school |
| 17 | `DLCXBGMXXXXXX016` | BGM / lagu | 「JAP」　abingdon boys school |
| 18 | `DLCXBGMXXXXXX017` | BGM / lagu | 「WE aRE」　abingdon boys school |
| 19 | `DLCXBGMXXXXXX018` | BGM / lagu | 「落涙2015～奪われし背中～」　石川智晶 |
| 20 | `DLCXBGMXXXXXX019` | BGM / lagu | 「逆光2015～許されざる者ここにあり～」　石川智晶 |
| 21 | `DLCXBGMXXXXXX020` | BGM / lagu | 「涙腺2015～蒲公英情歌～」　石川智晶 |
| 22 | `DLCXBGMXXXXXX021` | BGM / lagu | 「青の中の青」　石川智晶 |
| 23 | `DLCXBGMXXXXXX022` | BGM / lagu | 「前夜」　石川智晶 |
| 24 | `DLCXBGMXXXXXX024` | BGM / lagu | 「ティル・ナ・ノーグ」　石川智晶 |
| 25 | `DLCXUNLOCKXXX000` | Unlock | 第二衣装 全開放 |
| 26 | `DLCXUNLOCKXXX001` | Unlock | 取得技 全解放 |
| 27 | `PLCOS00003XXX000` | Kostum spesial | 伊達政宗　特別衣装【 袴 Ver. 】 |
| 28 | `PLCOS00004XXX007` | Kostum spesial | 伊達政宗　特別衣装【 DMCダンテ Ver. 】 |
| 29 | `PLCOS00008XXX009` | Kostum spesial | 伊達政宗　特別衣装【 テイルズ オブ ゼスティリア 「スレイ」 Ver. 】 |
| 30 | `PLCOS00103XXX001` | Kostum spesial | 真田幸村　特別衣装【 蒼竜 Ver. 】 |
| 31 | `PLCOS00106XXX016` | Kostum spesial | 真田幸村　特別衣装【 新日本プロレス 「オカダ・カズチカ」 Ver. 】 |
| 32 | `PLCOS00203XXX002` | Kostum spesial | 石田三成　特別衣装【 DMCバージル Ver. 】 |
| 33 | `PLCOS00205XXX010` | Kostum spesial | 石田三成　特別衣装【 テイルズ オブ ゼスティリア 「ミクリオ」 Ver. 】 |
| 34 | `PLCOS00303XXX003` | Kostum spesial | 徳川家康　特別衣装【 学園BASARA Ver. 】 |
| 35 | `PLCOS00305XXX017` | Kostum spesial | 徳川家康　特別衣装【T.M.Revolution　HOT LIMIT Ver. 】 |
| 36 | `PLCOS00306XXX026` | Kostum spesial | 徳川家康　特別衣装【 ストリートファイターIV 「リュウ」 Ver. 】 |
| 37 | `PLCOS00404XXX018` | Kostum spesial | 雑賀孫市　特別衣装【 バイオハザード3 「ジル」 Ver. 】 |
| 38 | `PLCOS00604XXX021` | Kostum spesial | 前田慶次　特別衣装【 バイオハザード5 「クリス」 Ver. 】 |
| 39 | `PLCOS00704XXX011` | Kostum spesial | 鶴姫　特別衣装【 テイルズ オブ ゼスティリア 「エドナ」 Ver. 】 |
| 40 | `PLCOS01603XXX008` | Kostum spesial | 立花宗茂　特別衣装【 ジャンボザビーくん Ver. 】 |
| 41 | `PLCOS02104XXX028` | Kostum spesial | かすが　特別衣装【 ストリートファイターIV 「春麗」 Ver. 】 |
| 42 | `PLCOS02305XXX019` | Kostum spesial | 片倉小十郎　特別衣装【 バイオハザード4 「レオン」  Ver. 】 |
| 43 | `PLCOS02804XXX020` | Kostum spesial | 松永久秀　特別衣装【 バイオハザード5 「ウェスカー」 Ver. 】 |
| 44 | `PLCOS03004XXX014` | Kostum spesial | 浅井長政　特別衣装【 新日本プロレス 「飯伏幸太」 Ver. 】 |
| 45 | `PLCOS03104XXX015` | Kostum spesial | 豊臣秀吉　特別衣装【 新日本プロレス 「棚橋弘至」 Ver. 】 |
| 46 | `PLCOS03303XXX004` | Kostum spesial | 柴田勝家　特別衣装【 絶対正義 Ver. 】 |
| 47 | `PLCOS03305XXX022` | Kostum spesial | 柴田勝家　特別衣装【 モンスターハンター レイアSシリーズ Ver. 】 |
| 48 | `PLCOS03403XXX005` | Kostum spesial | 島左近　特別衣装【 双刀功夫 Ver. 】 |
| 49 | `PLCOS03405XXX013` | Kostum spesial | 島左近　特別衣装【 新日本プロレス 「中邑真輔」 Ver. 】 |
| 50 | `PLCOS03504XXX023` | Kostum spesial | 後藤又兵衛　特別衣装【 モンスターハンター ドスランポス Ver. 】 |
| 51 | `PLCOS03703XXX006` | Kostum spesial | 井伊直虎　特別衣装【 ウェディング Ver. 】 |
| 52 | `PLCOS03706XXX024` | Kostum spesial | 井伊直虎　特別衣装【 モンスターハンター キリンシリーズ Ver. 】 |
| 53 | `PLCOS03707XXX012` | Kostum spesial | 井伊直虎　特別衣装【 テイルズ オブ ゼスティリア 「アリーシャ」 Ver. 】 |
| 54 | `PLCOS03804XXX025` | Kostum spesial | 足利義輝　特別衣装【 モンスターハンター シルバーソルシリーズ Ver. 】 |
| 55 | `PLCOS03904XXX029` | Kostum spesial | 京極マリア　特別衣装【 ストリートファイターIV 「ローズ」 Ver. 】 |
| 56 | `PLCOS04104XXX027` | Kostum spesial | 千利休　特別衣装【 ストリートファイターIV 「ケン」 Ver. 】 |
