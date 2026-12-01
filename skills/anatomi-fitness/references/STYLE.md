# anatomi-fitness: stil kitabı

## Kimlik (değişmez)

- **Zemin:** Mavi-gri `#BECAD0`, düz.
- **Figür:** Önden görünen gri anatomi figürü.
  - Gövde `#5C5B5C`, kas parçaları `#767779`, baş `#393839`, kontur `#101010`.
  - Gözler beyaz ve çekik.
  - Yüz, harf ya da logo yok.
- **Vurgu:** Anlatılan kas grubu kırmızıya (`#D64541`) döner ve söylendiği anda 3 kez yanıp söner.
- **Kart:** Beyaz polaroid, açık turkuaz iç zemin (`#E8FAF9`), üstte krem bant (`#F3D8B0`).
- **Yazı:**
  - Başlık ve madde metni: Nunito 900.
  - Etiketler: Caveat 700, el yazısı.
  - Başlığın altında kırmızı el çizimi bir çizgi çizilir.
- **Palet** (referans karelerinden ölçüldü):

  | Renk | Kod |
  |---|---|
  | Zemin | `#BECAD0` |
  | Panel | `#E8FAF9` |
  | Gri tonlar | `#767779`, `#5C5B5C`, `#393839` |
  | Kontur | `#101010` |
  | Bant | `#F3D8B0` |
  | Kırmızı vurgu | `#D64541` |
  | Yeşil onay | `#3C8D5A` |

- **Tempo:** Sahne 4–7 sn sürer. Sakin ama net bir tempo izlenir. Geçişler 0,3 sn'lik çözülmedir.

## Kas grupları (`vurgu`)

`boyun`, `trapez`, `omuz`, `gogus`, `kol`, `onkol`, `karin`, `yan`, `bacak`, `baldir`

Figürün oranları iki ayarla değişir:
- `boyun`: boyun kalınlığı, örneğin 0.75 ince, 1.35 kalın.
- `kutle`: genel kas hacmi.

## Sahne tipleri

| Tip | `veri` | Ne yapar |
|---|---|---|
| `baslik` | `yazi`, `vurgu` (kırmızı kelime), `alt` | Kanca ya da kapanış cümlesi |
| `figur` | `vurgu: [..]`, `etiket`, `not`, `an`, `not_an`, `boyun`, `kutle` | Figür ve el yazısı etiket |
| `karsilastir` | `sol` / `sag`: `{yazi, vurgu, boyun, kutle, isaret: x\|tik, an}` | İki bantlı polaroid kart |
| `liste` | `maddeler: [{yazi, set, an}]`, `vurgu`, `figur` | Numaralı hareket listesi, set × tekrar |
| `sayac` | `sayi`, `son`, `yazi`, `an` | Sayarak artan rakam |

## Yapma

- Gerçek kişi fotoğrafı ya da marka maskotu kullanma.
- "Garantili sonuç", tıbbi teşhis ya da tedavi önerisi verme.
- Bir karede 3'ten fazla kas grubunu vurgulama.
