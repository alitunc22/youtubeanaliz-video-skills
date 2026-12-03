"""Ortak dosyaları skill'lere dağıtır, testleri çalıştırır, zip + sha256 + MANIFEST üretir.

Kullanım: python paketle.py [--test-yok]
Çıktı: dist/<slug>-v<SURUM>.zip, dist/SHA256SUMS.txt, MANIFEST.json
"""
import hashlib
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

KOK = Path(__file__).resolve().parent
SURUM = '1.0.0'
ORTAK = KOK / 'ortak'

SKILLER = {
    'eskiz-anlatim': {
        'ad': 'Eskiz Anlatım',
        'ne_uretir': 'Beyaz kâğıtta kalemle çizilip renkli kalemle boyanan çizimler ve söylendikçe yazılan el yazısı başlıklarla anlatım videosu.',
        'uygun': 'Hayatta kalma, nasıl yapılır, ipucu ve "şu olursa ne yapmalı" videoları',
        'ilham': 'Sketchocalypse',
        'ornek': 'soguk-gece.json',
    },
    'eger-olsaydin': {
        'ad': 'Eğer Olsaydın',
        'ne_uretir': '"Eğer 1985\'te bakkal olsaydın?" gibi ikinci tekil şahısla anlatılan, düz renkli dönem sahneli ve büyük yıl kartlı hikâye videosu.',
        'uygun': 'Tarih, nostalji ve dönem hikâyeleri',
        'ilham': 'Senin Devrin',
        'ornek': 'bakkal-1985.json',
    },
    'anatomi-fitness': {
        'ad': 'Anatomi Fitness',
        'ne_uretir': 'Gri anatomi figüründe kırmızıyla yanıp sönen kas grubu, bantlı polaroid karşılaştırmalar ve set × tekrar listesiyle fitness anlatım videosu.',
        'uygun': 'Egzersiz, kas grubu ve duruş videoları',
        'ilham': 'Captain Workout',
        'ornek': 'boyun-kaslari.json',
    },
    'uyku-tarihi': {
        'ad': 'Uyku Tarihi',
        'ne_uretir': 'Ay ve mum ışığıyla aydınlanan katmanlı gece manzaraları, yavaş kamera ve sakin anlatımla uyumadan önce dinlenecek tarih videosu.',
        'uygun': 'Uyku için tarih, sakin belgesel ve dönem anlatımları',
        'ilham': 'Uyku ve Tarih',
        'ornek': 'orta-cag-kis-gecesi.json',
        'tarih': '2026-12-03',
    },
}
GEREKSINIM = 'Claude Code, Python 3.10+ ve numpy, Node.js 18+, FFmpeg; ses için Piper (ücretsiz) ya da OpenRouter anahtarı'


def dagit(slug):
    hedef = KOK / 'skills' / slug
    for ad in ('motor.py', 'doctor.py', 'uret.py'):
        shutil.copy2(ORTAK / ad, hedef / 'scripts' / ad)
    for alt in ('references', 'tests'):
        for f in (ORTAK / alt).glob('*'):
            (hedef / alt).mkdir(exist_ok=True)
            shutil.copy2(f, hedef / alt / f.name)
    shutil.copy2(ORTAK / 'LICENSE', hedef / 'LICENSE')
    shutil.copy2(ORTAK / 'assets' / 'fonts' / 'OFL.txt', hedef / 'assets' / 'fonts' / 'OFL.txt')
    b = SKILLER[slug]
    (hedef / 'README.md').write_text(f"""# {b['ad']} ({slug})

{b['ne_uretir']}

**Uygun konular:** {b['uygun']}
**Sürüm:** {SURUM} · **Lisans:** MIT (kod), OFL (yazı tipleri)

## Hızlı başlangıç

1. Bu klasörü `%USERPROFILE%\\.claude\\skills\\` (Mac/Linux: `~/.claude/skills/`) içine koy.
2. Kurulumu kontrol et: `python scripts/doctor.py` (ayrıntı: `references/KURULUM_TR.md`).
3. Claude Code'a yaz: `/{slug} konu: <konun>, 30 saniye, 9:16`
4. Video: `videolar/<ad>/renders/video.mp4`

Elle deneme (ses olmadan):

```
python scripts/uret.py examples/{b['ornek']} --ses yok --render --gif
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
""", encoding='utf-8')
    (hedef / 'CHANGELOG.md').write_text(f'# Değişiklikler\n\n## {SURUM} ({b.get("tarih", "2026-12-02")})\n\n- İlk sürüm.\n', encoding='utf-8')


def test(slug):
    r = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-q'],
                       cwd=KOK / 'skills' / slug, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f'  test {slug}:', (r.stderr.strip().splitlines() or ['?'])[-1])
    if r.returncode != 0:
        print(r.stderr[-3000:])
        raise SystemExit(f'{slug} testleri başarısız; paketlenmedi.')


def zip_yap(slug):
    dist = KOK / 'dist'; dist.mkdir(exist_ok=True)
    yol = dist / f'{slug}-v{SURUM}.zip'
    kaynak = KOK / 'skills' / slug
    with zipfile.ZipFile(yol, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(kaynak.rglob('*')):
            if f.is_file() and '__pycache__' not in f.parts and f.suffix != '.pyc':
                z.write(f, Path(slug) / f.relative_to(kaynak))
    h = hashlib.sha256(yol.read_bytes()).hexdigest()
    return yol, h


def main():
    manifest = {'surum': SURUM, 'depo': 'youtubeanaliz-video-skills', 'gereksinimler': GEREKSINIM, 'skiller': []}
    satirlar = []
    yalniz = sys.argv[sys.argv.index('--yalniz') + 1] if '--yalniz' in sys.argv else None
    eski = json.loads((KOK / 'MANIFEST.json').read_text(encoding='utf-8')) if yalniz else None
    for slug, b in SKILLER.items():
        if yalniz and slug != yalniz:
            # --yalniz: diğer skill'lere ve zip'lerine dokunma, MANIFEST kaydını koru
            kayit = next((k for k in eski['skiller'] if k['slug'] == slug), None)
            if kayit:
                manifest['skiller'].append(kayit)
                satirlar.append(f"{kayit['sha256']}  {kayit['zip']}")
            continue
        dagit(slug)
        if '--test-yok' not in sys.argv:
            test(slug)
        yol, h = zip_yap(slug)
        boyut = yol.stat().st_size
        print(f'  {yol.name}: {boyut / 1024:.0f} KB, sha256 {h[:16]}…')
        satirlar.append(f'{h}  {yol.name}')
        manifest['skiller'].append({'slug': slug, 'ad': b['ad'], 'ne_uretir': b['ne_uretir'], 'uygun': b['uygun'],
                                    'ilham': b['ilham'], 'zip': yol.name, 'sha256': h, 'boyut': boyut,
                                    'gif': f'onizleme/{slug}.gif', 'poster': f'onizleme/{slug}.jpg'})
    (KOK / 'dist' / 'SHA256SUMS.txt').write_text('\n'.join(satirlar) + '\n', encoding='utf-8')
    (KOK / 'MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print('MANIFEST.json yazıldı.')


if __name__ == '__main__':
    main()
