# Eskiz Anlatım (eskiz-anlatim)

Beyaz kâğıtta kalemle çizilip renkli kalemle boyanan çizimler ve söylendikçe yazılan el yazısı başlıklarla anlatım videosu.

**Uygun konular:** Hayatta kalma, nasıl yapılır, ipucu ve "şu olursa ne yapmalı" videoları
**Sürüm:** 1.0.0 · **Lisans:** MIT (kod), OFL (yazı tipleri)

## Hızlı başlangıç

1. Bu klasörü `%USERPROFILE%\.claude\skills\` (Mac/Linux: `~/.claude/skills/`) içine koy.
2. Kurulumu kontrol et: `python scripts/doctor.py` (ayrıntı: `references/KURULUM_TR.md`).
3. Claude Code'a yaz: `/eskiz-anlatim konu: <konun>, 30 saniye, 9:16`
4. Video: `videolar/<ad>/renders/video.mp4`

Elle deneme (ses olmadan):

```
python scripts/uret.py examples/soguk-gece.json --ses yok --render --gif
```

## Dosyalar

- `SKILL.md`: Claude'un okuduğu talimat
- `references/STYLE.md`: tarz kuralları ve sahne tipleri
- `references/PRODUCTION.md`: senaryo biçimi ve komutlar
- `references/QUALITY.md`: teslim öncesi kontroller
- `scripts/`: üretim kodu (`uret.py`, `motor.py`, `stil.py`, `doctor.py`)
- `examples/`: örnek senaryo
- `tests/`: `python -m unittest discover -s tests`

Hazırlayan: youtubeanaliz.com. Tarzın ilham kaynağı ve özgünlük notu: `references/SOURCES.md`.
