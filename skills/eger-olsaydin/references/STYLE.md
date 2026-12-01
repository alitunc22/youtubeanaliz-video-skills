# eger-olsaydin: stil kitabı

## Kimlik (değişmez)

- **Çizim dili:** Düz renk, kalın koyu kontur (`#1D0D06`, 5 birim), gölge ve gradyan yok.
- **Karakter:** Yuvarlak beyaz kafa, iki dikey nokta göz. Ağız yalnız ifade gerektiğinde çizilir.
  - Şapka seçenekleri: kasket, fötr, yemeni, yok.
  - Ceket rengi paletten seçilir.
  - Pozlar: `ayakta`, `oturuyor`, `el`.
  - İfadeler: `notr`, `gulumse`, `uzgun`.
- **Palet** (referans karelerinden ölçüldü):

  | Ad | Renk | Ad | Renk |
  |---|---|---|---|
  | krem | `#F7F2DA` | ahsap | `#945F42` |
  | duvar | `#D6C6AB` | ahsap2 | `#6D4731` |
  | duvar2 | `#BFB294` | acikahsap | `#BC8C5F` |
  | zeytin | `#687657` | gok | `#ABDDE9` |
  | koyu | `#4C4137` | kirmizi | `#B5452F` |
  | kiremit | `#C8643B` | yesil | `#5E8C4A` |

- **Yazı:** Nunito 900 yıl ve soru için, Nunito 700 alt satır için. Sahnelerde yazı çok azdır; anlatımı ses taşır.
- **Kamera:** Her sahnede yavaş yakınlaşma (`kamera: "ölçek,x,y"`, varsayılan `1.07,-30,-10`).
- **Tempo:**
  - Sahne 3–6 sn sürer ve her yeni olayda mekân değişir.
  - Yıl kartı 4–5 sn sürer.
  - Geçiş 0,3 sn'lik çözülmedir.

## Sahne tipleri

| Tip | `veri` | Ne yapar |
|---|---|---|
| `yil` | `ust`, `yil`, `yer`, `an` | Büyük yıl kartı (krem zemin) |
| `sahne` | `mekan`, `karakterler: [..]`, `esyalar: [..]`, `yazi`, `yazi_an`, `kamera`, `olcek`, `zemin` | Mekân, 1–3 karakter ve eşya |
| `yakin` | `sahne` ile aynı alanlar | Yakın çekim; karakter büyük ve alçakta |
| `soru` | `soru`, `alt` | Kapanış sorusu |

**Mekânlar:** `kahve`, `oda`, `tren`, `sokak`, `koy`, `duz`

**Eşyalar:** `cay`, `bavul`, `gazete`, `mektup`

**Karakter alanları:** `x` (0–1920), `sapka`, `ceket` (palet adı), `poz`, `ifade`, `an`, `yon` (`1` ya da `-1`), `olcek`

## Yapma

- Gerçek kişi, ünlü yüz ya da tanınan bir çizgi karakter çizme.
- Doğrulanmamış tarih, rakam ya da olay yazma.
- Karakterlere yüz detayı ekleme (burun, kaş). Sadelik bu tarzın imzasıdır.
