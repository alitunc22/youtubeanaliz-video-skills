"""Video skill motoru: senaryo.json -> seslendirme -> HyperFrames projesi -> MP4 (+ GIF).

Bu dosya üç skill'de de aynıdır; tarzı `stil.py` belirler.

Kullanım (skill klasöründen):
    python scripts/uret.py <senaryo.json> [--cikti KLASOR] [--ses piper|openrouter|yok]
                           [--render] [--gif] [--gif-sure 8]

Adımlar:
  1. Her sahnenin `metin` alanı seslendirilir (Piper yerel ve ücretsiz, OpenRouter isteğe bağlı ve ücretli, ya da `yok`).
  2. Sessizlikler en fazla 0,12 sn'ye kırpılır. Sahne süresi sesin süresine eşit olur, araya boşluk girmez.
  3. Kelime zamanları faster-whisper kuruluysa ondan, değilse konuşma bölgelerine göre hesaplanır.
  4. HyperFrames projesi yazılır: index.html, compositions/NN.html, assets/.
  5. İstenirse `npx hyperframes lint` ve `render` çalışır, ardından GIF üretilir.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path

HF = 'hyperframes@0.8.173'
SR = 24000
ARA = 0.1        # sahneler arası nefes (sn)
GECIS = 0.3      # görsel örtüşme (sn)
SON_BEKLE = 0.8  # son karede bekleme (sn)
BOYUT = {'16:9': (1920, 1080), '9:16': (1080, 1920), '1:1': (1080, 1080)}


# ----------------------------------------------------------------- yardımcılar
def kos(cmd, **kw):
    """Komutu çalıştırır; hata olursa çıktının sonunu gösterip durur."""
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode != 0:
        print((r.stdout or '')[-2000:], (r.stderr or '')[-2000:], sep='\n', file=sys.stderr)
        raise SystemExit(f'Komut başarısız: {" ".join(map(str, cmd[:3]))} …')
    return r.stdout


def npx():
    return shutil.which('npx') or shutil.which('npx.cmd') or 'npx'


def wav_oku(yol: Path):
    import numpy as np
    with wave.open(str(yol), 'rb') as w:
        assert w.getsampwidth() == 2 and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype('float32') / 32768.0


def wav_yaz(yol: Path, y):
    import numpy as np
    y = np.clip(y, -1, 1)
    with wave.open(str(yol), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype('<i2').tobytes())


def donustur(kaynak: Path, hedef: Path, loudnorm=False):
    af = ['-af', 'loudnorm=I=-15:TP=-1.5:LRA=7'] if loudnorm else []
    kos(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', str(kaynak), *af,
         '-ar', str(SR), '-ac', '1', '-c:a', 'pcm_s16le', str(hedef)])


def konusma_bolgeleri(y, esik_db=-40.0, pencere=0.02):
    """Enerjisi eşik üstündeki bölgeler: [(bas_sn, son_sn), ...]."""
    import numpy as np
    n = int(pencere * SR)
    if len(y) < n:
        return [(0.0, len(y) / SR)]
    k = len(y) // n
    rms = np.sqrt(np.mean(y[:k * n].reshape(k, n) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms / (rms.max() + 1e-12))
    aktif = db > esik_db
    bolgeler, bas = [], None
    for i, a in enumerate(aktif):
        if a and bas is None:
            bas = i
        if not a and bas is not None:
            bolgeler.append((bas * pencere, i * pencere)); bas = None
    if bas is not None:
        bolgeler.append((bas * pencere, k * pencere))
    # 60 ms'den kısa kesintileri birleştir
    birlesik = []
    for b in bolgeler:
        if birlesik and b[0] - birlesik[-1][1] < 0.06:
            birlesik[-1] = (birlesik[-1][0], b[1])
        else:
            birlesik.append(b)
    return birlesik or [(0.0, len(y) / SR)]


def bosluk_kirp(y, max_ara=0.12, kenar=0.02):
    """Sessizlikleri en fazla max_ara saniyeye indirir, baş/son sessizliği atar."""
    import numpy as np
    parcalar = []
    bolgeler = konusma_bolgeleri(y)
    for i, (a, b) in enumerate(bolgeler):
        a = max(0, int((a - kenar) * SR)); b = min(len(y), int((b + kenar) * SR))
        parcalar.append(y[a:b])
        if i < len(bolgeler) - 1:
            ara = bolgeler[i + 1][0] - bolgeler[i][1]
            parcalar.append(np.zeros(int(min(ara, max_ara) * SR), dtype='float32'))
    return np.concatenate(parcalar)


# ----------------------------------------------------------------- seslendirme
def ses_piper(metin, hedef: Path, ayar):
    exe = os.environ.get('PIPER_EXE') or ayar.get('piper_exe') or shutil.which('piper')
    model = os.environ.get('PIPER_MODEL') or ayar.get('piper_model')
    if not exe or not model:
        raise SystemExit('Piper bulunamadı. PIPER_EXE ve PIPER_MODEL ortam değişkenlerini ayarla '
                         '(bkz. references/KURULUM_TR.md) ya da --ses yok kullan.')
    ham = hedef.with_suffix('.piper.wav')
    r = subprocess.run([exe, '-m', model, '-f', str(ham), '--sentence-silence', '0.1',
                        '--length-scale', str(ayar.get('hiz', 1.0))],
                       input=metin, capture_output=True, text=True, encoding='utf-8',
                       env=dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONUTF8='1'))
    if r.returncode != 0 or not ham.exists():
        raise SystemExit('Piper ses üretemedi: ' + (r.stderr or '')[-500:])
    donustur(ham, hedef); ham.unlink()


def ses_openrouter(metin, hedef: Path, ayar):
    anahtar = os.environ.get('OPENROUTER_API_KEY', '').strip()
    if not anahtar:
        raise SystemExit('OPENROUTER_API_KEY tanımlı değil; ücretli istek gönderilmedi.')
    govde = {'model': ayar.get('model', 'fish-audio/drama-3'), 'input': (ayar.get('stil_etiketi', '') + ' ' + metin).strip(),
             'response_format': 'mp3'}
    if ayar.get('voice'):
        govde['voice'] = ayar['voice']
    veri = json.dumps(govde, ensure_ascii=False).encode('utf-8')
    son = ''
    for deneme in range(3):
        req = urllib.request.Request('https://openrouter.ai/api/v1/audio/speech', data=veri, method='POST', headers={
            'Content-Type': 'application/json; charset=utf-8', 'Authorization': 'Bearer ' + anahtar})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                ses = r.read()
            if len(ses) > 2000:
                mp3 = hedef.with_suffix('.mp3'); mp3.write_bytes(ses)
                donustur(mp3, hedef); mp3.unlink()
                return
            son = f'kısa yanıt ({len(ses)} bayt)'
        except urllib.error.HTTPError as e:
            son = f'HTTP {e.code}'
            if e.code in (400, 401, 402, 403):
                break
        time.sleep(5 * (deneme + 1))
    raise SystemExit(f'OpenRouter seslendirme başarısız: {son}')


_WHISPER = {}


def whisper_hizala(wav: Path, kelimeler, dil):
    """faster-whisper kelimelerini betik kelimelerine dizi eşlemesiyle bağlar; eşleşmeyenleri ara değerler."""
    import difflib
    from faster_whisper import WhisperModel  # isteğe bağlı bağımlılık
    ad = os.environ.get('WHISPER_MODEL', 'small')
    if ad not in _WHISPER:
        _WHISPER[ad] = WhisperModel(ad, device='cpu', compute_type='int8')
    segs, _ = _WHISPER[ad].transcribe(str(wav), language=dil or None, word_timestamps=True)
    duyulan = [(norm(w.word), w.start) for s in segs for w in s.words]
    if not duyulan:
        return None
    betik = [norm(k) for k in kelimeler]
    zaman = [None] * len(betik)
    for a, b, n in difflib.SequenceMatcher(None, betik, [d for d, _ in duyulan], autojunk=False).get_matching_blocks():
        for i in range(n):
            zaman[a + i] = duyulan[b + i][1]
    if sum(z is not None for z in zaman) < 0.5 * len(zaman):
        return None
    bilinen = [(i, z) for i, z in enumerate(zaman) if z is not None]
    for i in range(len(zaman)):
        if zaman[i] is None:
            once = max(((j, z) for j, z in bilinen if j < i), default=(-1, 0.0))
            sonra = min(((j, z) for j, z in bilinen if j > i), default=(len(zaman), duyulan[-1][1]))
            zaman[i] = once[1] + (sonra[1] - once[1]) * (i - once[0]) / (sonra[0] - once[0])
    for i in range(1, len(zaman)):
        zaman[i] = max(zaman[i], zaman[i - 1])
    return [round(z, 3) for z in zaman]


def kelime_zamanlari(wav: Path, kelimeler, sure, dil='tr'):
    """faster-whisper varsa gerçek zamanlar; yoksa konuşma bölgelerine harf uzunluğuyla dağıtım."""
    try:
        z = whisper_hizala(wav, kelimeler, dil)
        if z:
            return z, 'whisper'
    except ImportError:
        pass
    except Exception as e:  # model indirilemedi ya da çözümleme hatası
        print('  (kelime zamanı: whisper kullanılamadı:', str(e)[:80], ')')
    y = wav_oku(wav)
    bolgeler = konusma_bolgeleri(y)
    toplam_konusma = sum(b - a for a, b in bolgeler) or sure
    agirlik = [max(1, len(k)) for k in kelimeler]
    toplam = sum(agirlik)
    zamanlar, birikim = [], 0.0
    for a in agirlik:
        hedef = birikim / toplam * toplam_konusma  # konuşma süresi içinde konum
        t, kalan = bolgeler[0][0], hedef
        for b0, b1 in bolgeler:
            if kalan <= b1 - b0:
                t = b0 + kalan; break
            kalan -= b1 - b0
        else:
            t = bolgeler[-1][1]
        zamanlar.append(round(t, 3)); birikim += a
    return zamanlar, 'orantılı'


def seslendir(senaryo, proje: Path, motor: str):
    ayar = senaryo.get('ses', {})
    vo = proje / 'assets' / 'vo'; vo.mkdir(parents=True, exist_ok=True)
    sonuc = []
    for i, s in enumerate(senaryo['sahneler'], 1):
        metin = s.get('metin', '').strip()
        kelimeler = metin.split()
        if motor == 'yok' or not metin:
            sure = float(s.get('sure') or max(2.5, 0.42 * len(kelimeler) + 0.6))
            zaman = [round(sure * 0.85 * j / max(1, len(kelimeler)), 3) for j in range(len(kelimeler))]
            sonuc.append({'sure': round(sure, 3), 'kelimeler': kelimeler, 'zaman': zaman, 'ses': None, 'yontem': 'sessiz'})
            continue
        ham = vo / f'{i:02d}.ham.wav'
        (ses_piper if motor == 'piper' else ses_openrouter)(s.get('okunus', metin), ham, ayar)
        kirpik = vo / f'{i:02d}.kirpik.wav'
        wav_yaz(kirpik, bosluk_kirp(wav_oku(ham)))
        hedef = vo / f'{i:02d}.wav'
        donustur(kirpik, hedef, loudnorm=True)
        ham.unlink(); kirpik.unlink()
        sure = len(wav_oku(hedef)) / SR
        zaman, yontem = kelime_zamanlari(hedef, kelimeler, sure, senaryo.get('dil', 'tr'))
        print(f'  sahne {i}: {sure:.2f} sn, kelime zamanı {yontem}')
        sonuc.append({'sure': round(sure, 3), 'kelimeler': kelimeler, 'zaman': zaman,
                      'ses': f'assets/vo/{i:02d}.wav', 'yontem': yontem})
    return sonuc


# ----------------------------------------------------------------- kompozisyon
FX = {
    'up':     ('{opacity:0,y:50}', 0.5, 'power3.out'),
    'fade':   ('{opacity:0}', 0.45, 'power2.out'),
    'pop':    ('{opacity:0,scale:0.3,rotation:-10}', 0.45, 'back.out(2.2)'),
    'big':    ('{opacity:0,scale:1.25}', 0.6, 'power3.out'),
    'left':   ('{opacity:0,x:-80}', 0.5, 'power3.out'),
    'right':  ('{opacity:0,x:80}', 0.5, 'power3.out'),
    'draw':   ('{scaleX:0}', 0.5, 'power3.inOut'),
    'drop':   ('{opacity:0,y:-120,rotation:6}', 0.6, 'bounce.out'),
}


class Baglam:
    """Stil fonksiyonlarına verilen yardımcı: kelimeye ya da orana göre an seçimi."""

    def __init__(self, kelimeler, no, format_, kok: Path):
        self.kelimeler = kelimeler; self.no = no; self.format = format_; self.kok = kok
        self.dikey = format_ == '9:16'

    def w(self, an=0):
        """an: kelime (ilk geçtiği yer), 0-1 arası oran ya da tam sayı kelime no."""
        n = max(1, len(self.kelimeler))
        if isinstance(an, str):
            hedef = norm(an)
            for i, k in enumerate(self.kelimeler):
                if norm(k).startswith(hedef) or hedef.startswith(norm(k)) and norm(k):
                    return i
            return 0
        if isinstance(an, float) and 0 <= an <= 1:
            return min(n - 1, int(an * n))
        return max(0, min(n - 1, int(an)))

    def bul(self, kelime, baslangic=0):
        """Ekrandaki kelimeyi anlatımda baslangic'tan itibaren arar; yoksa None."""
        h = norm(kelime)
        if not h:
            return None
        for i in range(max(0, baslangic), len(self.kelimeler)):
            k = norm(self.kelimeler[i])
            if k and (k == h or (len(h) >= 4 and k.startswith(h[:4]))):
                return i
        return None

    def sirali(self, kelimeler, baslangic=0):
        """Ekrandaki kelime dizisi için anlatım indeksleri (artan sırada)."""
        son, sonuc = baslangic, []
        for j, k in enumerate(kelimeler):
            i = self.bul(k, son)
            if i is None:
                i = min(len(self.kelimeler) - 1, son + (1 if j else 0)) if self.kelimeler else 0
            sonuc.append(i); son = i
        return sonuc


def norm(s):
    s = s.replace('İ', 'i').replace('I', 'ı').lower()
    return re.sub(r'[^0-9a-zçğıöşüâîû]', '', s)


def font_css(stil, kok: Path):
    css = []
    for aile, kalinlik, dosya in stil.FONTLAR:
        css.append(f"@font-face{{font-family:'{aile}';font-weight:{kalinlik};font-display:block;"
                   f"src:url('assets/fonts/{dosya}') format('woff2')}}")
    return ''.join(css)


def sahne_dosyasi(stil, no, s, ses, format_, kok):
    cid = f's{no:02d}'
    ctx = Baglam(ses['kelimeler'], no, format_, kok)
    govde = stil.sahne(s.get('tip', 'metin'), s.get('veri', {}), s, ctx)
    off = GECIS if no > 1 else 0.0
    W = [round(t + off, 3) for t in (ses['zaman'] or [0.0])]
    fx = dict(FX, **getattr(stil, 'FX', {}))
    fx_js = ','.join(f'"{k}":[{v[0]},{v[1]},"{v[2]}"]' for k, v in fx.items())
    sure = ses['sure'] + off
    giris = f'tl.from("#{cid}", {{opacity:0, duration:{GECIS}, ease:"none"}}, 0);' if no > 1 else ''
    css = stil.CSS.replace('#ID', '#' + cid)
    return f"""<!doctype html>
<html><head><meta charset="UTF-8" /></head><body><template>
<style>{font_css(stil, kok)}{css}</style>
<div id="{cid}" data-composition-id="{cid}" data-width="{BOYUT[format_][0]}" data-height="{BOYUT[format_][1]}">
{govde}
</div>
<script>
(function () {{
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  const R = document.getElementById("{cid}");
  const W = {json.dumps(W)};
  const FX = {{{fx_js}}};
  const an = (el) => W[Math.min(+(el.dataset.w || 0), W.length - 1)] + (+(el.dataset.d || 0));
  {giris}
  R.querySelectorAll("[data-fx]").forEach(function (el) {{
    const f = FX[el.dataset.fx]; if (!f) return;
    tl.from(el, Object.assign({{}}, f[0], {{ duration: f[1], ease: f[2] }}), Math.max(0, an(el) - 0.08));
  }});
  // Çizim: içindeki çizgiler kalemle çiziliyor gibi belirir
  R.querySelectorAll("[data-ciz]").forEach(function (g) {{
    const sure = +(g.dataset.ciz || 1.2);
    const yollar = g.querySelectorAll("path,line,circle,ellipse,rect,polyline,polygon");
    yollar.forEach(function (p, i) {{
      if (!p.getTotalLength) return;
      const L = Math.ceil(p.getTotalLength()) + 2;
      p.style.strokeDasharray = L; p.style.strokeDashoffset = L;
      tl.to(p, {{ strokeDashoffset: 0, duration: sure / Math.max(1, yollar.length) * 1.6, ease: "power1.inOut" }},
            an(g) + i * sure / Math.max(1, yollar.length));
    }});
  }});
  // Boya: çizimden sonra renk dolgusu gelir
  R.querySelectorAll("[data-boya]").forEach(function (el) {{
    tl.from(el, {{ opacity: 0, duration: 0.5, ease: "power1.out" }}, an(el) + (+el.dataset.boya || 0));
  }});
  // Sayaç: data-say hedef sayıya kadar sayar
  R.querySelectorAll("[data-say]").forEach(function (el) {{
    const o = {{ v: 0 }}, hedef = +el.dataset.say, son = el.dataset.son || "";
    el.textContent = "0" + son;
    tl.to(o, {{ v: hedef, duration: 1.2, ease: "power2.out", onUpdate: function () {{ el.textContent = Math.round(o.v) + son; }} }}, an(el));
  }});
  // Vurgu: yanıp sönen dikkat (ör. kas grubu)
  R.querySelectorAll("[data-vurgu]").forEach(function (el) {{
    tl.fromTo(el, {{ opacity: 0.25 }}, {{ opacity: 1, duration: 0.35, repeat: 3, yoyo: true, ease: "sine.inOut" }}, an(el));
  }});
  // Kamera: yavaş yaklaşma (Ken Burns)
  R.querySelectorAll("[data-kamera]").forEach(function (el) {{
    const [s, x, y] = (el.dataset.kamera || "1.08,0,0").split(",").map(Number);
    tl.fromTo(el, {{ scale: 1, x: 0, y: 0 }}, {{ scale: s, x: x, y: y, duration: {round(sure, 3)}, ease: "none" }}, 0);
  }});
  window.__timelines["{cid}"] = tl;
}})();
</script>
</template></body></html>
"""


def proje_yaz(stil, senaryo, sesler, proje: Path, skill_kok: Path):
    format_ = senaryo.get('format', '16:9')
    if format_ not in BOYUT:
        raise SystemExit(f'Geçersiz format: {format_} (16:9, 9:16 ya da 1:1)')
    G, Y = BOYUT[format_]
    (proje / 'compositions').mkdir(parents=True, exist_ok=True)
    fontlar = proje / 'assets' / 'fonts'; fontlar.mkdir(parents=True, exist_ok=True)
    for _, _, dosya in stil.FONTLAR:
        shutil.copy2(skill_kok / 'assets' / 'fonts' / dosya, fontlar / dosya)
    hosts, audios, t = [], [], 0.0
    n = len(senaryo['sahneler'])
    for i, (s, ses) in enumerate(zip(senaryo['sahneler'], sesler), 1):
        (proje / 'compositions' / f'{i:02d}.html').write_text(
            sahne_dosyasi(stil, i, s, ses, format_, skill_kok), encoding='utf-8')
        bas = t - GECIS if i > 1 else 0.0
        son = t + ses['sure'] + (SON_BEKLE if i == n else ARA)
        hosts.append(f'  <div id="s{i:02d}-host" class="clip" data-composition-id="s{i:02d}" '
                     f'data-composition-src="compositions/{i:02d}.html" data-start="{bas:.3f}" '
                     f'data-duration="{son - bas:.3f}" data-track-index="{i}" data-width="{G}" data-height="{Y}"></div>')
        if ses['ses']:
            audios.append(f'  <audio id="vo-{i:02d}" class="clip" src="{ses["ses"]}" data-start="{t:.3f}" '
                          f'data-duration="{ses["sure"]:.3f}" data-track-index="50" data-volume="1"></audio>')
        t += ses['sure'] + ARA
    toplam = round(t - ARA + SON_BEKLE, 3)
    (proje / 'index.html').write_text(f"""<!doctype html>
<html lang="{senaryo.get('dil', 'tr')}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={G}, height={Y}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{G}px; height:{Y}px; overflow:hidden; background:{stil.ZEMIN}; }}
#root {{ position:relative; width:{G}px; height:{Y}px; }}
#root > .clip {{ position:absolute; inset:0; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{toplam}" data-width="{G}" data-height="{Y}">
{chr(10).join(hosts)}
{chr(10).join(audios)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = gsap.timeline({{ paused: true }});
</script>
</body>
</html>
""", encoding='utf-8')
    ad = re.sub(r'[^a-z0-9-]', '-', proje.name.lower()).strip('-') or 'video'
    (proje / 'meta.json').write_text(json.dumps({'id': ad, 'name': ad}, indent=2), encoding='utf-8')
    (proje / 'hyperframes.json').write_text(json.dumps({'paths': {'assets': 'assets'}}, indent=2), encoding='utf-8')
    (proje / 'package.json').write_text(json.dumps({'name': ad, 'private': True, 'type': 'module', 'scripts': {
        'dev': f'npx --yes {HF} preview', 'check': f'npx --yes {HF} check',
        'render': f'npx --yes {HF} render'}}, indent=2), encoding='utf-8')
    (proje / 'senaryo.json').write_text(json.dumps(senaryo, ensure_ascii=False, indent=2), encoding='utf-8')
    return toplam


def gif_yap(mp4: Path, gif: Path, sure=8.0, bas=0.0, genislik=480, fps=12):
    kos(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', str(bas), '-t', str(sure), '-i', str(mp4),
         '-vf', f'fps={fps},scale={genislik}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];'
                f'[b][p]paletteuse=dither=bayer:bayer_scale=4', '-loop', '0', str(gif)])


def senaryo_oku(yol: Path):
    s = json.loads(yol.read_text(encoding='utf-8'))
    if not isinstance(s.get('sahneler'), list) or not s['sahneler']:
        raise SystemExit('senaryo.json içinde en az bir sahne olmalı ("sahneler": [...]).')
    for i, sh in enumerate(s['sahneler'], 1):
        if not isinstance(sh, dict) or 'tip' not in sh:
            raise SystemExit(f'{i}. sahnede "tip" alanı yok.')
    return s


def calistir(stil, skill_kok: Path, argv=None):
    p = argparse.ArgumentParser(description=f'{stil.AD}: senaryodan video üretir.')
    p.add_argument('senaryo', type=Path)
    p.add_argument('--cikti', type=Path, help='Proje klasörü (varsayılan: senaryo adıyla ./videolar/<ad>)')
    p.add_argument('--ses', choices=['piper', 'openrouter', 'yok'], help='Senaryodaki ses.motor değerini ezer')
    p.add_argument('--render', action='store_true', help='Lint + MP4 render')
    p.add_argument('--gif', action='store_true', help='Render sonrası önizleme GIF üret')
    p.add_argument('--gif-sure', type=float, default=8.0)
    p.add_argument('--kalite', default='standard', choices=['draft', 'standard', 'high'])
    a = p.parse_args(argv)
    senaryo = senaryo_oku(a.senaryo)
    proje = a.cikti or Path('videolar') / a.senaryo.stem
    proje.mkdir(parents=True, exist_ok=True)
    motor = a.ses or senaryo.get('ses', {}).get('motor', 'piper')
    print(f'[1/4] Seslendirme ({motor})')
    sesler = seslendir(senaryo, proje, motor)
    print('[2/4] Sahneler yazılıyor')
    toplam = proje_yaz(stil, senaryo, sesler, proje, skill_kok)
    print(f'      {len(sesler)} sahne, {toplam:.1f} sn -> {proje}')
    if not (a.render or a.gif):
        print('Render için: --render (önizleme: proje klasöründe `npx --yes %s preview`)' % HF)
        return proje
    print('[3/4] Kontrol (hyperframes lint)')
    cikti = kos([npx(), '--yes', HF, 'lint'], cwd=proje)
    if re.search(r'[1-9]\d* error', cikti):
        print(cikti[-1500:]); raise SystemExit('Lint hatası var; render yapılmadı.')
    print('[4/4] Render')
    (proje / 'renders').mkdir(exist_ok=True)
    mp4 = proje / 'renders' / 'video.mp4'
    kos([npx(), '--yes', HF, 'render', '--quality', a.kalite, '-o', str(mp4.resolve())], cwd=proje)
    print('      MP4:', mp4)
    if a.gif:
        gif = proje / 'renders' / 'onizleme.gif'
        gif_yap(mp4, gif, sure=min(a.gif_sure, toplam))
        print('      GIF:', gif)
    return proje
