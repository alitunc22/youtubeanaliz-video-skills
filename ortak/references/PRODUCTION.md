# Üretim akışı

## 1. Senaryoyu yaz (`senaryo.json`)

```json
{
  "baslik": "Videonun adı",
  "dil": "tr",
  "format": "16:9",
  "ses": {"motor": "piper", "hiz": 1.0},
  "sahneler": [
    {"tip": "<sahne tipi>", "metin": "Bu sahnede söylenecek cümle.", "veri": {"...": "..."}}
  ]
}
```

- **`format`:** `16:9` (YouTube), `9:16` (Shorts/Reels) ya da `1:1`.
- **`metin`:** Sahnenin seslendirmesi. Her sahne 1–2 kısa cümle olur. Bir sahne 3–6 sn sürer.
- **`okunus`** (isteğe bağlı): Seste farklı okunması gereken metin, ör. `"youtubeanaliz nokta com"`. Ekranda `metin` görünür.
- **`veri`:** Sahne tipine özel alanlar (bkz. `STYLE.md`).
  - `an` alanı, öğenin ekrana gireceği anı belirler. Değeri bir kelime (`"çay"`), bir oran (`0.5`) ya da kelime sırası olabilir.
  - Öğe, o kelime söylendiği anda belirir.
- **`sure`:** Yalnızca `--ses yok` kullanılırken sahnenin süresi (sn).

## 2. Üret

```powershell
python scripts/uret.py senaryo.json --cikti videolar/ad            # yalnız proje
python scripts/uret.py senaryo.json --cikti videolar/ad --render   # + MP4
python scripts/uret.py senaryo.json --cikti videolar/ad --render --gif
```

Betik şu adımları uygular:

1. **Seslendirme:** Her sahne ayrı ayrı seslendirilir.
2. **Sessizlik kırpma:** Sessizlikler en fazla 0,12 sn'ye kırpılır. Sahneler arasında 0,1 sn nefes kalır, başka boşluk olmaz.
3. **Kelime zamanları:** faster-whisper kuruluysa konuşmayla hizalanır, değilse tahmin edilir.
4. **HyperFrames projesi:**
   - `index.html` ve `compositions/NN.html` dosyaları yazılır.
   - Sahneler 0,3 sn örtüşerek geçer.
   - Sahne süresi, sesin süresine eşittir.
5. **Kontrol ve render:** `npx hyperframes lint` çalışır, ardından `render`. İstenirse `renders/onizleme.gif` de üretilir.

## 3. Önizle ve düzelt

Proje klasöründe şu komutu çalıştır:

```powershell
npx --yes hyperframes@0.8.173 preview
```

- Tarayıcıda zaman çizelgesi açılır.
- Senaryoyu değiştirip `uret.py` betiğini yeniden çalıştırırsan proje baştan yazılır.

## 4. Yeni öğe çizmek

Stil, `scripts/stil.py` içindeki SVG parçalarıyla çizilir.

- Yeni bir ikon, mekân ya da poz eklerken `STYLE.md` kurallarına uy: renkler paletten, çizgi kalınlığı ve köşe tipi aynı olmalı.
- Eklediğin öğeyi `tests/` altındaki örnekle dene.
