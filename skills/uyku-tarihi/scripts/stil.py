"""uyku-tarihi tarzı: uyumadan önce dinlenecek, yavaş anlatılan tarih videoları.
Gece mavisi katmanlı siluet manzaralar, ay ve mum ışığı, yavaş kamera, çok az yazı.

Sahne tipleri: acilis, manzara, yakin, kapanis. Ayrıntı: references/STYLE.md
"""
import html

AD = 'uyku-tarihi'
ZEMIN = '#121A2B'
FONTLAR = [('Nunito', 700, 'nunito-700.woff2'), ('Nunito', 900, 'nunito-900.woff2')]

R = {
    'gece': '#121A2B', 'gece2': '#1C2740', 'gok': '#26344F', 'dag': '#2F3E5A', 'dag2': '#3B4C6B',
    'sis': '#4A5B78', 'ay': '#EFE6CC', 'krem': '#E9DFC6', 'mum': '#F2B65A', 'mum2': '#E08A3C',
    'kor': '#C46A3A', 'duvar': '#2B2A3E', 'duvar2': '#363349', 'ahsap': '#4A3A33', 'ahsap2': '#3A2D29',
    'toz': '#9AA6B8', 'deniz': '#1A2A44', 'kum': '#4E4A5E', 'agac': '#1B2A33',
}

# Yeni efektler (motor FX sözlüğüne eklenir): yavaş belirme
FX = {
    'yavas': ('{opacity:0}', 2.4, 'sine.inOut'),
    'suzul': ('{opacity:0,y:24}', 2.8, 'sine.out'),
}

CSS = """
#ID{position:absolute;inset:0;container-type:size;background:#121A2B;color:#E9DFC6;font-family:'Nunito',sans-serif;overflow:hidden}
#ID svg *{transform-box:fill-box;transform-origin:center}
#ID .tuval{position:absolute;inset:0;width:100%;height:100%}
#ID .acilis{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2.4cqh;text-align:center;padding:0 10cqw}
#ID .seri{font-weight:900;font-size:3.2cqh;letter-spacing:.32em;text-transform:uppercase;color:#F2B65A;opacity:.85}
#ID .acilis b{font-weight:900;font-size:10cqh;line-height:1.05;color:#EFE6CC}
#ID .acilis span{font-weight:700;font-size:4.2cqh;color:#9AA6B8}
#ID .alt{position:absolute;left:50%;bottom:7cqh;transform:translateX(-50%);font-weight:700;font-size:4.2cqh;color:#E9DFC6;
  opacity:.9;white-space:nowrap;text-shadow:0 0 2cqh rgba(18,26,43,.9)}
#ID .kapanis{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3cqh;text-align:center;padding:0 10cqw}
#ID .kapanis b{font-weight:900;font-size:8cqh;color:#EFE6CC}
#ID .kapanis span{font-weight:700;font-size:4cqh;color:#9AA6B8}
@container (orientation: portrait){
  #ID .acilis b{font-size:5.4cqh} #ID .acilis span{font-size:2.6cqh} #ID .seri{font-size:1.9cqh}
  #ID .alt{font-size:2.5cqh;white-space:normal;width:84cqw;text-align:center;bottom:16cqh}
  #ID .kapanis b{font-size:4.8cqh} #ID .kapanis span{font-size:2.4cqh}
}
"""

MEKANLAR = ('koy', 'kale', 'liman', 'col', 'sehir', 'orman', 'oda')
NESNELER = ('mum', 'kitap', 'harita', 'kumsaati', 'fener')


def e(s):
    return html.escape(str(s))


def _yildizlar(tohum, adet=70, ust=620):
    """Deterministik yıldız alanı (rastgelelik yok, her render aynı)."""
    x, parca = tohum * 7919 + 17, []
    for i in range(adet):
        x = (x * 1103515245 + 12345) % 2147483648
        px = x % 1920
        x = (x * 1103515245 + 12345) % 2147483648
        py = x % ust
        r = 1.4 + (i % 3) * 0.8
        op = 0.35 + (i % 5) * 0.12
        parca.append(f'<circle cx="{px}" cy="{py}" r="{r}" fill="{R["ay"]}" opacity="{op:.2f}"/>')
    return ''.join(parca)


def _isik(pid, x, y, r, renk, guc=0.55, w=0):
    """Yumuşak ışık halesi (ay, mum, pencere). data-fx=yavas ile yavaşça yanar."""
    return (f'<radialGradient id="{pid}"><stop offset="0" stop-color="{renk}" stop-opacity="{guc}"/>'
            f'<stop offset="1" stop-color="{renk}" stop-opacity="0"/></radialGradient>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{pid})" data-fx="yavas" data-w="{w}"/>')


def _gok(p, ay=(1460, 230), w=0):
    return (f'<linearGradient id="{p}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{R["gece"]}"/>'
            f'<stop offset="1" stop-color="{R["gok"]}"/></linearGradient><rect width="1920" height="1080" fill="url(#{p}g)"/>'
            + _yildizlar(len(p)) + _isik(p + 'ay', ay[0], ay[1], 260, R['ay'], 0.35, w)
            + f'<circle cx="{ay[0]}" cy="{ay[1]}" r="62" fill="{R["ay"]}"/>'
            f'<circle cx="{ay[0] - 16}" cy="{ay[1] + 10}" r="12" fill="{R["krem"]}" opacity=".6"/>')


def _pencere(p, x, y, w=34, h=44, wn=0):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{R["mum"]}" data-fx="yavas" data-w="{wn}"/>'
            + _isik(f'{p}p{x}-{y}', x + w / 2, y + h / 2, 90, R['mum'], 0.35, wn))


def _ev(p, x, zemin, w, h, wn):
    return (f'<rect x="{x}" y="{zemin - h}" width="{w}" height="{h}" fill="{R["duvar"]}"/>'
            f'<path d="M{x - 16} {zemin - h} L{x + w / 2} {zemin - h - h * 0.5} L{x + w + 16} {zemin - h} Z" fill="{R["duvar2"]}"/>'
            + _pencere(p, x + w * 0.32, zemin - h * 0.62, w * 0.3, h * 0.3, wn))


def _cam(x, zemin, h, renk=None):
    renk = renk or R['agac']
    return (f'<path d="M{x} {zemin - h} L{x + h * 0.22} {zemin - h * 0.55} L{x + h * 0.12} {zemin - h * 0.55} '
            f'L{x + h * 0.3} {zemin} L{x - h * 0.3} {zemin} L{x - h * 0.12} {zemin - h * 0.55} '
            f'L{x - h * 0.22} {zemin - h * 0.55} Z" fill="{renk}"/>')


def _kar(tohum, adet=90):
    """Deterministik kar taneleri; yavaşça belirir."""
    x, parca = tohum * 104729 + 7, []
    for i in range(adet):
        x = (x * 1103515245 + 12345) % 2147483648
        px = x % 1920
        x = (x * 1103515245 + 12345) % 2147483648
        py = x % 1080
        parca.append(f'<circle cx="{px}" cy="{py}" r="{2 + i % 3}" fill="{R["krem"]}" opacity="{0.35 + (i % 4) * 0.1:.2f}"/>')
    return f'<g data-fx="suzul" data-w="0">{"".join(parca)}</g>'


def mekan(ad, p, ctx):
    w1, w2 = ctx.w(0.15), ctx.w(0.4)
    if ad == 'koy':
        return (_gok(p, w=w1)
                + f'<path d="M0 700 Q400 600 900 680 T1920 650 L1920 1080 L0 1080 Z" fill="{R["dag"]}"/>'
                + _ev(p, 420, 820, 200, 170, w2) + _ev(p, 700, 840, 240, 200, w2) + _ev(p, 1120, 830, 210, 180, w2)
                + f'<path d="M0 820 Q480 770 960 830 T1920 810 L1920 1080 L0 1080 Z" fill="{R["dag2"]}"/>'
                + f'<path d="M780 640 q-30 -60 10 -110 q30 -40 0 -90" fill="none" stroke="{R["toz"]}" stroke-width="10" '
                  f'stroke-linecap="round" opacity=".35" data-fx="suzul" data-w="{w2}"/>'
                + _cam(260, 900, 260) + _cam(1640, 900, 300))
    if ad == 'kale':
        kule = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{1000 - y}" fill="{R["duvar"]}"/>'
                       + ''.join(f'<rect x="{x + i * w / 4}" y="{y - 24}" width="{w / 8}" height="24" fill="{R["duvar"]}"/>' for i in range(4))
                       for x, y, w in ((700, 420, 120), (1100, 380, 130), (880, 520, 220)))
        return (_gok(p, ay=(420, 220), w=w1)
                + f'<path d="M0 860 Q500 700 960 700 T1920 860 L1920 1080 L0 1080 Z" fill="{R["dag"]}"/>'
                + kule + _pencere(p, 740, 520, 30, 44, w2) + _pencere(p, 1150, 480, 30, 44, w2) + _pencere(p, 975, 600, 34, 50, w2)
                + f'<line x1="1165" y1="380" x2="1165" y2="290" stroke="{R["duvar2"]}" stroke-width="8"/>'
                  f'<path d="M1165 290 l70 20 l-70 20 Z" fill="{R["kor"]}" opacity=".8"/>'
                + f'<path d="M0 960 Q700 900 1300 960 T1920 940 L1920 1080 L0 1080 Z" fill="{R["dag2"]}"/>')
    if ad == 'liman':
        yansima = ''.join(f'<rect x="{1460 - 60 + (i % 3) * 20}" y="{700 + i * 34}" width="{120 - i * 8}" height="6" rx="3" '
                          f'fill="{R["ay"]}" opacity="{0.45 - i * 0.035:.2f}"/>' for i in range(10))
        return (_gok(p, w=w1)
                + f'<rect y="680" width="1920" height="400" fill="{R["deniz"]}"/>' + yansima
                + f'<path d="M520 760 h420 l-50 70 h-320 Z" fill="{R["ahsap2"]}"/>'
                  f'<line x1="720" y1="760" x2="720" y2="430" stroke="{R["ahsap"]}" stroke-width="10"/>'
                  f'<path d="M730 450 q120 120 0 280 Z" fill="{R["krem"]}" opacity=".55"/>'
                  f'<path d="M710 470 q-100 100 0 250 Z" fill="{R["krem"]}" opacity=".4"/>'
                + f'<rect x="0" y="800" width="380" height="40" fill="{R["ahsap"]}"/>'
                  f'<rect x="300" y="660" width="14" height="140" fill="{R["ahsap"]}"/>'
                + f'<rect x="288" y="630" width="38" height="44" rx="6" fill="{R["mum"]}" data-fx="yavas" data-w="{w2}"/>'
                + _isik(p + 'fn', 307, 652, 140, R['mum'], 0.45, w2))
    if ad == 'col':
        cadir = ''.join(f'<path d="M{x - 110} 860 L{x} 720 L{x + 110} 860 Z" fill="{R["duvar"]}"/>'
                        f'<path d="M{x - 20} 860 L{x} 800 L{x + 20} 860 Z" fill="{R["mum"]}" data-fx="yavas" data-w="{w2}"/>'
                        + _isik(f'{p}c{x}', x, 830, 120, R['mum'], 0.4, w2) for x in (780, 1120))
        palmiye = ''.join(f'<path d="M{x} 860 q10 -120 -10 -230" fill="none" stroke="{R["agac"]}" stroke-width="16"/>'
                          + ''.join(f'<path d="M{x - 10} 630 q{d * 70} -40 {d * 140} 10" fill="none" stroke="{R["agac"]}" stroke-width="12" stroke-linecap="round"/>' for d in (-1, 1))
                          for x in (360, 1560))
        return (_gok(p, ay=(560, 200), w=w1)
                + f'<path d="M0 760 Q300 680 700 740 T1400 720 T1920 760 L1920 1080 L0 1080 Z" fill="{R["kum"]}"/>'
                + palmiye + cadir
                + f'<path d="M0 880 Q600 820 1100 880 T1920 870 L1920 1080 L0 1080 Z" fill="{R["dag"]}"/>')
    if ad == 'sehir':
        cati = ''
        for i, x in enumerate(range(80, 1900, 170)):
            h = 220 + (i * 53) % 160
            cati += f'<rect x="{x}" y="{900 - h}" width="150" height="{h}" fill="{R["duvar"] if i % 2 else R["duvar2"]}"/>'
            if i % 3 == 1:
                cati += _pencere(p, x + 58, 900 - h + 50, 30, 40, w2)
        return (_gok(p, w=w1)
                + f'<circle cx="960" cy="560" r="130" fill="{R["duvar2"]}"/><rect x="830" y="560" width="260" height="340" fill="{R["duvar2"]}"/>'
                  f'<rect x="1180" y="330" width="40" height="570" fill="{R["duvar2"]}"/><path d="M1170 330 l30 -70 l30 70 Z" fill="{R["duvar2"]}"/>'
                + cati + f'<rect y="900" width="1920" height="180" fill="{R["dag"]}"/>')
    if ad == 'orman':
        return (_gok(p, ay=(960, 210), w=w1)
                + ''.join(_cam(x, 820, 300 + (x % 5) * 30, R['dag']) for x in range(60, 1920, 160))
                + f'<path d="M820 1080 Q930 930 955 830 L965 830 Q990 930 1100 1080 Z" fill="{R["kum"]}" opacity=".35"/>'
                + ''.join(_cam(x, 1000, 420 + (x % 4) * 40) for x in (120, 380, 1540, 1800))
                + f'<rect x="1020" y="860" width="10" height="120" fill="{R["ahsap"]}"/>'
                  f'<rect x="1004" y="830" width="42" height="40" rx="6" fill="{R["mum"]}" data-fx="yavas" data-w="{w2}"/>'
                + _isik(p + 'fn', 1025, 850, 160, R['mum'], 0.45, w2))
    if ad == 'oda':
        return (f'<rect width="1920" height="1080" fill="{R["duvar"]}"/>'
                + f'<rect x="1180" y="150" width="420" height="440" fill="{R["gece"]}"/>'
                + f'<circle cx="1470" cy="290" r="48" fill="{R["ay"]}"/>'
                  f'<rect x="1180" y="150" width="420" height="440" fill="none" stroke="{R["ahsap2"]}" stroke-width="22"/>'
                  f'<line x1="1390" y1="150" x2="1390" y2="590" stroke="{R["ahsap2"]}" stroke-width="14"/>'
                + f'<rect y="760" width="1920" height="320" fill="{R["ahsap2"]}"/>'
                  f'<rect x="420" y="700" width="900" height="60" fill="{R["ahsap"]}"/>'
                + nesne('kitap', 700, 700, 0.9, p, w2) + nesne('mum', 1040, 700, 0.9, p, w2))
    raise SystemExit(f'uyku-tarihi: bilinmeyen mekân "{ad}" ({", ".join(MEKANLAR)})')


def nesne(ad, x, y, s, p, w):
    if ad == 'mum':
        c = (f'<rect x="-34" y="-190" width="68" height="190" rx="8" fill="{R["krem"]}"/>'
             f'<line x1="0" y1="-190" x2="0" y2="-214" stroke="{R["ahsap2"]}" stroke-width="5"/>'
             f'<path d="M0 -290 q26 40 0 76 q-26 -36 0 -76 Z" fill="{R["mum"]}" data-fx="yavas" data-w="{w}"/>'
             f'<ellipse cx="0" cy="0" rx="80" ry="14" fill="{R["ahsap"]}"/>'
             + _isik(f'{p}m{x}', 0, -250, 330, R['mum'], 0.5, w))
    elif ad == 'kitap':
        c = (f'<path d="M-180 0 L-170 -110 Q-90 -140 0 -100 Q90 -140 170 -110 L180 0 Q90 -30 0 0 Q-90 -30 -180 0 Z" fill="{R["krem"]}"/>'
             + ''.join(f'<path d="M{-150 + i * 0} {-80 + i * 18} q60 -14 120 4" fill="none" stroke="{R["toz"]}" stroke-width="4" opacity=".7"/>' for i in range(4))
             + ''.join(f'<path d="M30 {-84 + i * 18} q60 -18 120 -4" fill="none" stroke="{R["toz"]}" stroke-width="4" opacity=".7"/>' for i in range(4))
             + f'<line x1="0" y1="-100" x2="0" y2="0" stroke="{R["ahsap2"]}" stroke-width="4"/>')
    elif ad == 'harita':
        c = (f'<path d="M-240 0 L-220 -200 L-80 -180 L60 -210 L230 -190 L250 0 L90 -20 L-60 10 Z" fill="{R["krem"]}" opacity=".9"/>'
             f'<path d="M-180 -60 q60 -80 140 -40 t160 -30" fill="none" stroke="{R["kor"]}" stroke-width="6" stroke-dasharray="14 12" data-fx="yavas" data-w="{w}"/>'
             f'<circle cx="120" cy="-130" r="14" fill="{R["kor"]}"/>'
             f'<path d="M-120 -150 q30 -20 60 0 q-30 20 -60 0" fill="{R["toz"]}" opacity=".6"/>')
    elif ad == 'kumsaati':
        c = (f'<rect x="-110" y="-320" width="220" height="24" rx="8" fill="{R["ahsap"]}"/><rect x="-110" y="-24" width="220" height="24" rx="8" fill="{R["ahsap"]}"/>'
             f'<path d="M-80 -296 h160 q0 90 -70 140 q70 50 70 132 h-160 q0 -82 70 -132 q-70 -50 -70 -140 Z" fill="{R["krem"]}" opacity=".35"/>'
             f'<path d="M-60 -24 q60 -70 120 0 Z" fill="{R["mum2"]}"/><path d="M-50 -260 h100 q-10 50 -50 90 q-40 -40 -50 -90 Z" fill="{R["mum2"]}" data-fx="fade" data-w="0"/>'
             f'<line x1="0" y1="-160" x2="0" y2="-40" stroke="{R["mum2"]}" stroke-width="4" data-fx="yavas" data-w="{w}"/>')
    elif ad == 'fener':
        c = (f'<path d="M-50 -300 q50 -50 100 0" fill="none" stroke="{R["ahsap"]}" stroke-width="10"/>'
             f'<rect x="-80" y="-300" width="160" height="30" rx="8" fill="{R["ahsap"]}"/>'
             f'<rect x="-66" y="-270" width="132" height="230" rx="10" fill="{R["mum"]}" opacity=".85" data-fx="yavas" data-w="{w}"/>'
             f'<rect x="-80" y="-40" width="160" height="40" rx="8" fill="{R["ahsap"]}"/>'
             + _isik(f'{p}f{x}', 0, -160, 340, R['mum'], 0.5, w))
    else:
        raise SystemExit(f'uyku-tarihi: bilinmeyen nesne "{ad}" ({", ".join(NESNELER)})')
    return f'<g transform="translate({x} {y}) scale({s})">{c}</g>'


def _alt(veri, ctx):
    if not veri.get('yazi'):
        return ''
    return f'<div class="alt" data-fx="suzul" data-w="{ctx.w(veri.get("yazi_an", 0.2))}">{e(veri["yazi"])}</div>'


def sahne(tip, veri, s, ctx):
    p = f'u{ctx.no:02d}'
    if tip == 'acilis':
        return (f'<svg class="tuval" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice"><g data-kamera="1.04,0,0">'
                f'{_gok(p, ay=(960, 300), w=0)}</g></svg>'
                f'<div class="acilis"><div class="seri" data-fx="yavas" data-w="0">{e(veri.get("seri", "Uyku için tarih"))}</div>'
                f'<b data-fx="suzul" data-w="0">{e(veri.get("baslik", s.get("metin", "")))}</b>'
                + (f'<span data-fx="yavas" data-w="{ctx.w(veri.get("an", 0.5))}">{e(veri["alt"])}</span>' if veri.get('alt') else '')
                + '</div>')
    if tip == 'manzara':
        kamera = veri.get('kamera', '1.06,0,-12')
        return (f'<svg class="tuval" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">'
                f'<g data-kamera="{kamera}">{mekan(veri.get("mekan", "koy"), p, ctx)}'
                f'{_kar(ctx.no) if veri.get("kar") else ""}</g></svg>{_alt(veri, ctx)}')
    if tip == 'yakin':
        ad = veri.get('nesne', 'mum')
        kamera = veri.get('kamera', '1.08,0,10')
        return (f'<svg class="tuval" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice"><g data-kamera="{kamera}">'
                f'<rect width="1920" height="1080" fill="{R["duvar"]}"/><rect y="760" width="1920" height="320" fill="{R["ahsap2"]}"/>'
                f'{nesne(ad, 960, 800, 1.5, p, ctx.w(0.2))}</g></svg>{_alt(veri, ctx)}')
    if tip == 'kapanis':
        return (f'<svg class="tuval" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice"><g data-kamera="1.03,0,0">'
                f'{_gok(p, ay=(960, 260), w=0)}</g></svg>'
                f'<div class="kapanis"><b data-fx="suzul" data-w="0">{e(veri.get("soz", "İyi uykular."))}</b>'
                + (f'<span data-fx="yavas" data-w="{ctx.w(0.5)}">{e(veri["alt"])}</span>' if veri.get('alt') else '')
                + '</div>')
    raise SystemExit(f'uyku-tarihi: bilinmeyen sahne tipi "{tip}" (acilis, manzara, yakin, kapanis)')
