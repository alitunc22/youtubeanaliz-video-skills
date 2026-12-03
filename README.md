# youtubeanaliz video skills

These are Claude Code skills that produce a narrated explainer video in a specific style. You give a topic; Claude writes the script, voices it and renders an MP4 with HyperFrames on your own computer. Everything is free. Instructions and voiceover are in Turkish.

The usage guide in Turkish is on [youtubeanaliz.com/p/video-skill.html](https://www.youtubeanaliz.com/p/video-skill.html).

| Skill | Ne üretir |
|---|---|
| [`eskiz-anlatim`](skills/eskiz-anlatim) | Beyaz kâğıtta kalemle çizilip boyanan çizimler ve el yazısı başlıklarla anlatım videosu |
| [`eger-olsaydin`](skills/eger-olsaydin) | "Eğer 1985'te bakkal olsaydın?" tarzında, düz renkli dönem sahneli hikâye videosu |
| [`anatomi-fitness`](skills/anatomi-fitness) | Kas grubunun kırmızıyla yandığı anatomi figürü ve polaroid karşılaştırmalı fitness videosu |
| [`uyku-tarihi`](skills/uyku-tarihi) | Ay ve mum ışığıyla aydınlanan gece manzaraları, yavaş kamera ve sakin anlatımla uyumadan önce dinlenecek tarih videosu |

## Kurulum (kısaca)

1. [Releases](../../releases) sayfasından istediğin skill'in zip'ini indir.
2. Zip'i aç ve çıkan klasörü `%USERPROFILE%\.claude\skills\` (Mac/Linux: `~/.claude/skills/`) içine koy.
3. Skill klasöründe `python scripts/doctor.py` çalıştır. `HAZIR` yazmalı.
4. Claude Code'a yaz: `/eskiz-anlatim konu: <konun>, 30 saniye, 9:16`

Gerekenler: Claude Code, Python 3.10+ ve numpy, Node.js 18+, FFmpeg. Ses için ücretsiz Piper ya da kendi OpenRouter anahtarın.

## Doğrulama

Her sürümde `SHA256SUMS.txt` yayımlanır. Windows'ta kontrol:

```
certutil -hashfile eskiz-anlatim-v1.0.0.zip SHA256
```

Her skill'in testleri: skill klasöründe `python -m unittest discover -s tests`.

## Lisans

Kod MIT. `assets/fonts` içindeki yazı tipleri SIL Open Font License 1.1. Tarzların ilham aldığı herkese açık kanallar her skill'in `references/SOURCES.md` dosyasında yazılı; bu kanalların görselleri, karakterleri ya da adları skill'lerde kullanılmaz.

---

# GitHub'a yükleme rehberi (site sahibi için)

Bu bölüm yalnızca dosyaları ilk kez GitHub'a koyarken lazım. Komut satırı gerekmez; her şey github.com'da tarayıcıdan yapılır.

## 1. Hesap ve depo

1. github.com'da ücretsiz bir hesap aç (zaten varsa giriş yap).
2. Sağ üstteki **+** → **New repository**.
3. Repository name: `youtubeanaliz-video-skills`. **Public** seçili olsun. "Add a README file" kutusunu **işaretleme**.
4. **Create repository**.

## 2. Dosyaları yükle

1. Açılan sayfada **uploading an existing file** bağlantısına tıkla.
2. Bilgisayarındaki `youtubeanaliz-video-skills` klasörünü aç. Şunları seçip tarayıcı penceresine sürükle:
   - `skills` klasörü
   - `onizleme` klasörü
   - `README.md`
   - `MANIFEST.json`
   - `paketle.py` ve `ortak` klasörü (isteğe bağlı; skill'leri yeniden paketlemek için)

   **`dist` klasörünü sürükleme**; zip'ler bir sonraki adımda Release'e eklenir.
3. Altta **Commit changes**.

## 3. Sürümü (Release) oluştur

1. Depo sayfasında sağdaki **Releases** → **Create a new release**.
2. **Choose a tag** kutusuna `v1.0.0` yaz ve **Create new tag** seç.
3. Release title: `v1.0.0`.
4. Alttaki dosya alanına `dist` klasöründeki 4 dosyayı sürükle:
   - `eskiz-anlatim-v1.0.0.zip`
   - `eger-olsaydin-v1.0.0.zip`
   - `anatomi-fitness-v1.0.0.zip`
   - `SHA256SUMS.txt`
5. **Publish release**.

## 4. Siteye bağla

GitHub kullanıcı adını Claude'a söyle. `youtubeanaliz-blogger/video-skill/skiller.json` içindeki `KULLANICI_ADI` yer tutucusu değiştirilir, site yeniden derlenir ve bağlantılar kontrol edilir.
