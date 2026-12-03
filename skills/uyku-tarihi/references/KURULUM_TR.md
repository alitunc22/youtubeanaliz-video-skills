# Kurulum (Windows, Mac, Linux)

Bu skill Claude Code ile kullanılır. Video senin bilgisayarında üretilir. Varsayılan ses yerel ve ücretsizdir.

## 1. Skill klasörünü yerleştir

Zip'i aç. İçinden çıkan klasörü (ör. `eskiz-anlatim`) şu konuma taşı:

| Sistem | Konum |
|---|---|
| Windows | `%USERPROFILE%\.claude\skills\` |
| Mac / Linux | `~/.claude/skills/` |

Klasörün içinde doğrudan `SKILL.md` dosyası görünmeli. Görünmüyorsa iç içe iki klasör olmuş demektir.

## 2. Gerekli programlar (bir kez)

| Program | Neden | Windows kurulumu |
|---|---|---|
| Python 3.10+ ve numpy | Üretim betikleri | python.org, ardından `python -m pip install numpy` |
| Node.js 18+ | HyperFrames render | nodejs.org (LTS) |
| FFmpeg | Ses ve video işleme | `winget install Gyan.FFmpeg` |

Mac'te `brew install python node ffmpeg` yeterli.

## 3. Ses (birini seç)

**Piper (önerilen, ücretsiz, yerel):**

1. `python -m pip install piper-tts`
2. Türkçe ses modelini indir: Piper ses listesinden `tr_TR-dfki-medium.onnx` ve `.onnx.json` dosyaları.
3. İki ortam değişkeni ayarla (Windows PowerShell):

```powershell
setx PIPER_EXE "piper"
setx PIPER_MODEL "C:\sesler\tr_TR-dfki-medium.onnx"
```

**OpenRouter (isteğe bağlı, ücretli):**

- Kendi anahtarını yalnızca ortam değişkenine yaz: `setx OPENROUTER_API_KEY "..."`.
- Anahtarı hiçbir dosyaya ya da senaryoya yazma.
- Senaryoda `"ses": {"motor": "openrouter", "voice": "<ses kimliği>"}` kullan.

**Sessiz deneme:** `--ses yok` seçeneği ses üretmez. Görüntüyü denemek için uygundur.

## 4. Daha doğru kelime zamanlaması (isteğe bağlı)

`python -m pip install faster-whisper` komutunu çalıştır. Kurulu değilse zamanlar konuşma bölgelerinden tahmin edilir. Bu da çalışır, ama yazıların ekrana giriş anı biraz kayabilir.

## 5. Kontrol

Skill klasöründe şu komutu çalıştır:

```powershell
python scripts/doctor.py
```

Sonuç satırı `HAZIR` olmalı.

## 6. İlk video

Claude Code'a şunu yaz:

```
/<skill-adı> konu: soğukta hayatta kalmanın 3 yolu, 30 saniye
```

Claude senaryoyu yazar, `scripts/uret.py` betiğini çalıştırır ve videoyu `videolar/<ad>/renders/video.mp4` konumuna koyar.

Elle çalıştırmak istersen:

```powershell
python scripts/uret.py examples/<ornek>.json --render --gif
```
