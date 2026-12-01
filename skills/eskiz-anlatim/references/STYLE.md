# eskiz-anlatim: stil kitabı

## Kimlik (değişmez)

- **Zemin:** Düz beyaz kâğıt `#FEFEFE`. Gradyan, gölge ve doku yok.
- **Çizgi:** Mürekkep `#2B292A`, 4,2 birim, yuvarlak uç ve köşe. Hafif titreme filtresi (`feTurbulence`) el çizimi hissi verir.
- **Sıra:** Önce kalem çizgisi çizilir (`data-ciz`), ardından renkli kalem taraması gelir (`data-boya`). Renk hiçbir zaman çizgiden önce görünmez.
- **Dolgu:** 35° eğik tarama ve altında %38 düz ton.
- **Palet** (referans karelerinden ölçüldü):

  | Ad | Renk | Kullanım |
  |---|---|---|
  | pas | `#DA6B46` | uyarı, ateş, vurgu |
  | kahve | `#85463A` | toprak, ahşap |
  | lacivert | `#2C5468` | giysi, başlık |
  | mavi | `#4684A9` | su, gökyüzü |
  | gri | `#8D8E8D` | nötr |
  | açık | `#CCCCC5` | ten, yüzey |
  | sarı | `#E2A83E` | alev çekirdeği, ışık |

- **Yazı:** Patrick Hand, BÜYÜK HARF, el yazısı başlık. Kelimeler söylendiği anda belirir. Başlık kartında kelimeler sırayla renk alır (lacivert, pas, kahve, mavi).
- **Kompozisyon:** Her karede tek ana çizim, ortada. Yazı çizimin üstünde ya da altında durur. Bol beyaz alan kalır.
- **Tempo:** Sahne 3–6 sn sürer. Çizim 1–1,5 sn'de tamamlanır. Geçiş 0,3 sn'lik çözülmedir.

## Sahne tipleri

| Tip | `veri` alanları | Ne yapar |
|---|---|---|
| `baslik` | `satirlar: [..]`, `renkli` | Açılış başlığı; kelimeler hemen yazılır |
| `cizim` | `ikon` ya da `ozel`, `yazi`, `konum: ust\|alt`, `an` | Tek çizim ve el yazısı alt yazı |
| `ikili` | `sol` / `sag`: `{ikon, yazi, isaret: x\|tik, an}` | Yanlış ve doğru karşılaştırma |
| `liste` | `baslik`, `maddeler: [{ikon, yazi, an}]` | Numaralı, küçük ikonlu madde listesi |
| `buyuk` | `yazi`, `renk`, `alt`, `an` | Dev tek söz (vurgu kapanışı) |

**Hazır ikonlar:** `ates`, `ev`, `insan`, `termometre`, `kar`, `su`, `cadir`, `ampul`, `kalp`, `canta`, `uyari`, `cop`, `ok`

**Özel çizim:** `"ozel": [["<path d>", "<renk adı ya da null>"], ...]` biçiminde verilir (200×200 görünüm).

## Yapma

- Fotoğraf, gradyan ve gölge kullanma.
- Bir karede birden fazla ana çizim gösterme (`ikili` sahnesi hariç).
- Uzun cümleleri ekrana yazma. Ekranda en fazla 5 kelime olur; anlatımın kalanını ses taşır.
