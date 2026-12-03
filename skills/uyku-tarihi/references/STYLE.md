# uyku-tarihi: stil kitabı

## Kimlik (değişmez)

- **Gece:** Her sahne gece. Gökyüzü koyu laciverten maviye yumuşak geçiş, sabit yıldızlar, ay ve ayın halesi.
- **Siluet:** Tepeler, evler, kale, ağaçlar konturu olmayan düz siluetler. Uzaktaki katman daha açık, yakındaki daha koyu.
- **Işık:** Renk yalnızca ışıktan gelir: ay (krem), pencere, mum ve fener (amber). Işıklar sahne başladıktan sonra yavaşça yanar (`yavas` efekti, 2,4 sn).
- **Palet:**

  | Ad | Renk | Ad | Renk |
  |---|---|---|---|
  | gece | `#121A2B` | ay | `#EFE6CC` |
  | gece2 | `#1C2740` | krem | `#E9DFC6` |
  | gok | `#26344F` | mum | `#F2B65A` |
  | dag | `#2F3E5A` | mum2 | `#E08A3C` |
  | dag2 | `#3B4C6B` | kor | `#C46A3A` |
  | duvar | `#2B2A3E` | ahsap | `#4A3A33` |
  | toz | `#9AA6B8` | deniz | `#1A2A44` |

- **Yazı:** Nunito 700/900, krem. Ekranda çok az yazı olur: açılış başlığı, isteğe bağlı kısa bir alt yazı ve kapanış sözü. Anlatımı ses taşır.
- **Kamera:** Çok yavaş yaklaşma (`kamera: "ölçek,x,y"`, manzara varsayılanı `1.06,0,-12`).
- **Tempo:**
  - Sahne 8–20 sn sürer.
  - Geçişler yumuşaktır; ani kesme, parlama ya da hızlı hareket yok.

## Sahne tipleri

| Tip | `veri` | Ne yapar |
|---|---|---|
| `acilis` | `seri`, `baslik`, `alt`, `an` | Gece göğü, küçük seri etiketi ("Uyku için tarih") ve başlık |
| `manzara` | `mekan`, `yazi`, `yazi_an`, `kamera`, `kar` | Katmanlı gece manzarası; `kar: true` hafif kar ekler |
| `yakin` | `nesne`, `yazi`, `yazi_an`, `kamera` | Masada tek nesne, mum ışığında |
| `kapanis` | `soz`, `alt` | Sakin kapanış ("İyi uykular.") |

**Mekânlar:** `koy`, `kale`, `liman`, `col`, `sehir`, `orman`, `oda`

**Nesneler:** `mum`, `kitap`, `harita`, `kumsaati`, `fener`

## Yapma

- Parlak renk, kırmızı uyarı, hızlı efekt ya da ani ses kullanma.
- Gerçek kişi, ünlü yüz ya da tanınan bir karakter çizme.
- Doğrulanmamış tarih, rakam ya da olay yazma.
- Ekranı yazıyla doldurma; bir karede en fazla bir kısa satır.
