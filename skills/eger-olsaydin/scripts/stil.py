"""eger-olsaydin tarzı: ikinci tekil şahısla dönem hikâyesi; düz renkli, kalın konturlu çizim sahneler,
yuvarlak beyaz kafalı karakterler, büyük yıl kartı ve yavaş kamera.

Sahne tipleri: yil, sahne, yakin, soru. Ayrıntı: references/STYLE.md
"""
import html

AD = 'eger-olsaydin'
ZEMIN = '#F7F2DA'
FONTLAR = [('Nunito', 700, 'nunito-700.woff2'), ('Nunito', 900, 'nunito-900.woff2')]

R = {  # karelerden ölçülen palet
    'krem': '#F7F2DA', 'duvar': '#D6C6AB', 'duvar2': '#BFB294', 'ahsap': '#945F42', 'ahsap2': '#6D4731',
    'acikahsap': '#BC8C5F', 'kontur': '#1D0D06', 'zeytin': '#687657', 'gok': '#ABDDE9', 'koyu': '#4C4137',
    'kirmizi': '#B5452F', 'kiremit': '#C8643B', 'yesil': '#5E8C4A', 'toprak': '#D9C39A', 'beyaz': '#FFFFFF',
    'lacivert': '#34495E', 'gri': '#8A8A86', 'sari': '#E2B44A',
}
K = f'stroke="{R["kontur"]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'

CSS = """
#ID{position:absolute;inset:0;container-type:size;background:#F7F2DA;color:#1D0D06;font-family:'Nunito',sans-serif;overflow:hidden}
#ID svg *{transform-box:fill-box;transform-origin:center}
#ID .tuval{position:absolute;inset:0;width:100%;height:100%}
#ID .yil{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2cqh;text-align:center}
#ID .yil b{font-weight:900;font-size:34cqh;line-height:.9;letter-spacing:-.02em;color:#1D0D06}
#ID .yil span{font-weight:700;font-size:6.5cqh;color:#6D4731;max-width:80cqw}
#ID .seri{font-weight:900;font-size:3.4cqh;letter-spacing:.2em;text-transform:uppercase;color:#B5452F}
#ID .alt{position:absolute;left:50%;bottom:6cqh;transform:translateX(-50%);background:#FFFFFF;border:.5cqh solid #1D0D06;
  border-radius:2cqh;padding:1.4cqh 3cqw;font-weight:900;font-size:5cqh;white-space:nowrap}
#ID .soru{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3cqh;text-align:center;padding:0 8cqw}
#ID .soru b{font-weight:900;font-size:11cqh;line-height:1.05}
#ID .soru span{font-weight:700;font-size:5cqh;color:#6D4731}
@container (orientation: portrait){
  #ID .yil b{font-size:18cqh} #ID .yil span{font-size:3.6cqh} #ID .alt{font-size:2.8cqh;white-space:normal;width:84cqw;text-align:center}
  #ID .soru b{font-size:6cqh} #ID .soru span{font-size:3cqh}
}
"""


def e(s):
    return html.escape(str(s))


# ------------------------------------------------------------ mekânlar (1920x1080)
def pencere(x, y, w, h, ic):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{R["gok"]}" {K}/>' + ic +
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" {K} stroke-width="14" stroke="{R["ahsap"]}"/>'
            f'<line x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}" {K} stroke="{R["ahsap"]}" stroke-width="10"/>')


def kavak(x, y, h):
    return f'<ellipse cx="{x}" cy="{y - h / 2}" rx="{h * 0.12}" ry="{h / 2}" fill="{R["yesil"]}" {K} stroke-width="3"/>'


def ev(x, y, w, h, cati='kiremit', govde='krem'):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{R[govde]}" {K}/>'
            f'<path d="M{x - 20} {y - h} L{x + w / 2} {y - h - h * 0.45} L{x + w + 20} {y - h} Z" fill="{R[cati]}" {K}/>'
            f'<rect x="{x + w * 0.15}" y="{y - h * 0.7}" width="{w * 0.22}" height="{h * 0.28}" fill="{R["gok"]}" {K} stroke-width="4"/>'
            f'<rect x="{x + w * 0.6}" y="{y - h * 0.55}" width="{w * 0.24}" height="{h * 0.55}" fill="{R["ahsap"]}" {K} stroke-width="4"/>')


def agac(x, y, s=1.0):
    return (f'<path d="M{x - 30 * s} {y} L{x - 18 * s} {y - 260 * s} L{x + 18 * s} {y - 260 * s} L{x + 30 * s} {y} Z" fill="{R["ahsap2"]}" {K}/>'
            f'<circle cx="{x}" cy="{y - 330 * s}" r="{150 * s}" fill="{R["yesil"]}" {K}/>'
            f'<circle cx="{x - 120 * s}" cy="{y - 270 * s}" r="{100 * s}" fill="{R["yesil"]}" {K}/>'
            f'<circle cx="{x + 130 * s}" cy="{y - 280 * s}" r="{105 * s}" fill="{R["yesil"]}" {K}/>')


def mekan(ad):
    if ad == 'kahve':
        return (f'<rect width="1920" height="1080" fill="{R["duvar"]}"/>'
                f'<rect y="560" width="1920" height="300" fill="{R["ahsap"]}" {K}/>'
                + ''.join(f'<line x1="{x}" y1="560" x2="{x}" y2="860" {K} stroke-width="3"/>' for x in range(160, 1920, 240))
                + pencere(1260, 150, 420, 300, kavak(1380, 450, 220) + kavak(1560, 450, 190))
                + f'<rect y="860" width="1920" height="220" fill="{R["acikahsap"]}" {K}/>'
                + f'<rect x="220" y="170" width="260" height="190" fill="{R["krem"]}" {K}/><circle cx="350" cy="265" r="60" fill="{R["beyaz"]}" {K}/>'
                + f'<line x1="350" y1="265" x2="350" y2="225" {K}/><line x1="350" y1="265" x2="380" y2="275" {K}/>')
    if ad == 'oda':
        desen = ''.join(f'<path d="M{x} 960 l40 -40 l40 40 l-40 40 Z" fill="{R["sari"] if i % 2 else R["yesil"]}" {K} stroke-width="3"/>'
                        for i, x in enumerate(range(420, 1500, 110)))
        return (f'<rect width="1920" height="1080" fill="{R["krem"]}"/>'
                + pencere(820, 120, 360, 300, '') +
                f'<path d="M820 120 q90 70 180 0 q90 70 180 0" fill="{R["beyaz"]}" {K} stroke-width="3"/>'
                f'<rect y="760" width="1920" height="320" fill="{R["acikahsap"]}" {K}/>'
                f'<rect x="360" y="870" width="1200" height="180" rx="20" fill="{R["kirmizi"]}" {K}/>' + desen +
                f'<rect x="120" y="560" width="560" height="200" rx="20" fill="{R["ahsap2"]}" {K}/>'
                f'<rect x="140" y="520" width="520" height="90" rx="30" fill="{R["kirmizi"]}" {K}/>'
                f'<rect x="1400" y="440" width="120" height="320" fill="{R["ahsap"]}" {K}/>')
    if ad == 'tren':
        return (f'<rect width="1920" height="1080" fill="{R["ahsap"]}"/>'
                + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1080" {K} stroke-width="3" stroke="{R["ahsap2"]}"/>' for x in range(0, 1920, 120))
                + pencere(700, 140, 900, 420, f'<rect x="700" y="420" width="900" height="140" fill="{R["yesil"]}"/>'
                          + ''.join(kavak(x, 430, 200 + (x % 3) * 30) for x in range(780, 1580, 130)))
                + f'<rect x="80" y="40" width="1760" height="40" fill="{R["ahsap2"]}" {K}/>'
                f'<rect y="800" width="1920" height="280" fill="{R["ahsap2"]}" {K}/>'
                f'<rect x="120" y="640" width="1680" height="70" rx="12" fill="{R["acikahsap"]}" {K}/>')
    if ad == 'sokak':
        return (f'<rect width="1920" height="1080" fill="{R["gok"]}"/>'
                f'<ellipse cx="300" cy="160" rx="120" ry="40" fill="{R["beyaz"]}" {K} stroke-width="3"/>'
                + ev(60, 800, 360, 360) + ev(480, 800, 300, 420, govde='duvar') + ev(1180, 800, 340, 380)
                + ev(1580, 800, 300, 330, govde='duvar')
                + f'<rect x="830" y="420" width="40" height="380" fill="{R["gri"]}" {K}/><path d="M800 420 h100 l-50 -120 Z" fill="{R["gri"]}" {K}/>'
                f'<rect y="800" width="1920" height="280" fill="{R["duvar2"]}" {K}/>'
                + ''.join(f'<ellipse cx="{x}" cy="{900 + (x % 2) * 60}" rx="40" ry="14" fill="none" {K} stroke-width="3"/>' for x in range(80, 1900, 150)))
    if ad == 'koy':
        return (f'<rect width="1920" height="1080" fill="{R["gok"]}"/>'
                f'<path d="M0 620 Q480 520 960 600 T1920 580 L1920 1080 L0 1080 Z" fill="{R["zeytin"]}" {K}/>'
                + ev(80, 760, 300, 260) + ev(1500, 760, 320, 280, govde='duvar')
                + agac(980, 780, 1.0)
                + f'<rect y="760" width="1920" height="320" fill="{R["toprak"]}" {K}/>')
    if ad == 'duz':
        return f'<rect width="1920" height="1080" fill="{R["duvar"]}"/><rect y="820" width="1920" height="260" fill="{R["acikahsap"]}" {K}/>'
    raise SystemExit(f'eger-olsaydin: bilinmeyen mekân "{ad}" (kahve, oda, tren, sokak, koy, duz)')


# ------------------------------------------------------------ karakter ve eşyalar
def karakter(x, zemin, olcek=1.0, sapka='kasket', ceket='ahsap', poz='ayakta', ifade='notr', w=0, d=0.0, yon=1):
    c = R.get(ceket, ceket)
    s = olcek
    bas = (f'<circle cx="0" cy="-470" r="72" fill="{R["beyaz"]}" {K}/>'
           f'<ellipse cx="-24" cy="-470" rx="7" ry="11" fill="{R["kontur"]}"/><ellipse cx="24" cy="-470" rx="7" ry="11" fill="{R["kontur"]}"/>')
    if ifade == 'gulumse':
        bas += f'<path d="M-22 -436 q22 18 44 0" fill="none" {K} stroke-width="4"/>'
    elif ifade == 'uzgun':
        bas += f'<path d="M-20 -428 q20 -14 40 0" fill="none" {K} stroke-width="4"/>'
    if sapka == 'kasket':
        bas += f'<path d="M-74 -500 q74 -70 148 0 q10 14 -4 18 h-150 q-12 -4 6 -18 Z" fill="{R["ahsap2"]}" {K}/><path d="M50 -486 h44 q6 8 -6 12 h-44" fill="{R["ahsap2"]}" {K}/>'
    elif sapka == 'fotr':
        bas += f'<rect x="-60" y="-575" width="120" height="70" rx="18" fill="{R["koyu"]}" {K}/><rect x="-100" y="-512" width="200" height="20" rx="10" fill="{R["koyu"]}" {K}/>'
    elif sapka == 'yemeni':
        bas = (f'<path d="M-95 -470 q0 -110 95 -110 q95 0 95 110 l20 90 h-230 Z" fill="{R["beyaz"]}" {K}/>'
               f'<circle cx="0" cy="-462" r="58" fill="{R["beyaz"]}" {K} stroke-width="3"/>'
               f'<ellipse cx="-20" cy="-462" rx="6" ry="10" fill="{R["kontur"]}"/><ellipse cx="20" cy="-462" rx="6" ry="10" fill="{R["kontur"]}"/>')
    govde = (f'<path d="M-70 -395 q70 -20 140 0 l16 200 h-172 Z" fill="{c}" {K}/>'
             f'<path d="M-18 -398 l18 60 l18 -60" fill="{R["beyaz"]}" {K} stroke-width="3"/>')
    if poz == 'oturuyor':
        bacak = (f'<path d="M-50 -195 h110 v40 h-60 v150 h-40 v-150 h-10 Z" fill="{R["koyu"]}" {K}/>'
                 f'<rect x="-14" y="-10" width="56" height="20" rx="8" fill="{R["kontur"]}"/>')
        govde = govde.replace('-395', '-395')
        kayma = 150
    else:
        bacak = (f'<rect x="-52" y="-195" width="44" height="185" fill="{R["koyu"]}" {K}/>'
                 f'<rect x="8" y="-195" width="44" height="185" fill="{R["koyu"]}" {K}/>'
                 f'<rect x="-60" y="-14" width="56" height="20" rx="8" fill="{R["kontur"]}"/><rect x="6" y="-14" width="56" height="20" rx="8" fill="{R["kontur"]}"/>')
        kayma = 0
    kol_sol = f'<path d="M-68 -380 l-30 160" fill="none" {K} stroke="{c}" stroke-width="34"/><path d="M-68 -380 l-30 160" fill="none" {K} stroke-width="5" stroke-opacity="0"/>'
    if poz == 'el':
        kol_sag = f'<path d="M68 -380 l60 -120" fill="none" stroke="{c}" stroke-width="34" stroke-linecap="round"/><circle cx="132" cy="-508" r="20" fill="{R["beyaz"]}" {K}/>'
    else:
        kol_sag = f'<path d="M68 -380 l30 160" fill="none" stroke="{c}" stroke-width="34" stroke-linecap="round"/><circle cx="100" cy="-212" r="20" fill="{R["beyaz"]}" {K}/>'
    kol_sol = f'<path d="M-68 -380 l-30 160" fill="none" stroke="{c}" stroke-width="34" stroke-linecap="round"/><circle cx="-100" cy="-212" r="20" fill="{R["beyaz"]}" {K}/>'
    return (f'<g transform="translate({x} {zemin + kayma * s}) scale({s * yon} {s})">'
            f'<g data-fx="up" data-w="{w}" data-d="{d}">{bacak}{kol_sol}{govde}{kol_sag}{bas}</g></g>')


def esya(ad, x, y, s=1.0, w=0):
    p = {
        'cay': (f'<ellipse cx="0" cy="0" rx="70" ry="16" fill="{R["beyaz"]}" {K}/>'
                f'<path d="M-32 -110 q-10 60 8 104 h48 q18 -44 8 -104 Z" fill="{R["kirmizi"]}" fill-opacity="0.9" {K}/>'
                f'<path d="M-30 -110 h60" {K}/>'),
        'bavul': (f'<rect x="-120" y="-150" width="240" height="150" rx="16" fill="{R["ahsap"]}" {K}/>'
                  f'<path d="M-40 -150 v-30 h80 v30" fill="none" {K}/><line x1="-120" y1="-90" x2="120" y2="-90" {K}/>'),
        'gazete': (f'<rect x="-110" y="-150" width="220" height="150" fill="{R["beyaz"]}" {K}/>'
                   f'<rect x="-90" y="-130" width="180" height="24" fill="{R["koyu"]}"/>'
                   + ''.join(f'<line x1="-90" y1="{-90 + i * 18}" x2="{90 if i % 2 else 40}" y2="{-90 + i * 18}" {K} stroke-width="4"/>' for i in range(4))),
        'mektup': (f'<rect x="-100" y="-130" width="200" height="130" fill="{R["beyaz"]}" {K}/>'
                   f'<path d="M-100 -130 l100 70 l100 -70" fill="none" {K}/>'),
    }.get(ad)
    if not p:
        raise SystemExit(f'eger-olsaydin: bilinmeyen eşya "{ad}" (cay, bavul, gazete, mektup)')
    return f'<g transform="translate({x} {y}) scale({s})"><g data-fx="pop" data-w="{w}">{p}</g></g>'


def sahne(tip, veri, s, ctx):
    if tip == 'yil':
        return (f'<div class="yil"><div class="seri" data-fx="fade" data-w="0">{e(veri.get("ust", "Eğer…"))}</div>'
                f'<b data-fx="big" data-w="0">{e(veri.get("yil", ""))}</b>'
                + (f'<span data-fx="up" data-w="{ctx.w(veri.get("an", 0.3))}">{e(veri["yer"])}</span>' if veri.get('yer') else '')
                + '</div>')
    if tip in ('sahne', 'yakin'):
        kisiler = veri.get('karakterler', [{}])
        n = len(kisiler)
        icerik = ''
        olcek = 1.5 if tip == 'yakin' else veri.get('olcek', 1.2)
        zemin = 1280 if tip == 'yakin' else veri.get('zemin', 1010)
        for i, k in enumerate(kisiler):
            x = k.get('x', 960 if n == 1 else 560 + i * (800 / max(1, n - 1)))
            icerik += karakter(x, zemin, olcek * k.get('olcek', 1.0), k.get('sapka', 'kasket'), k.get('ceket', 'ahsap'),
                               k.get('poz', 'ayakta'), k.get('ifade', 'notr'), ctx.w(k.get('an', 0)), 0.15 * i, k.get('yon', 1))
        for es in veri.get('esyalar', []):
            icerik += esya(es['ad'], es.get('x', 1300), es.get('y', 900), es.get('olcek', 1.0), ctx.w(es.get('an', 0.3)))
        kamera = veri.get('kamera', '1.07,-30,-10')
        alt = (f'<div class="alt" data-fx="up" data-w="{ctx.w(veri.get("yazi_an", 0))}">{e(veri["yazi"])}</div>'
               if veri.get('yazi') else '')
        return (f'<svg class="tuval" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">'
                f'<g data-kamera="{kamera}">{mekan(veri.get("mekan", "duz"))}{icerik}</g></svg>{alt}')
    if tip == 'soru':
        return (f'<div class="soru"><b data-fx="up" data-w="0">{e(veri.get("soru", s.get("metin", "")))}</b>'
                + (f'<span data-fx="fade" data-w="{ctx.w(0.5)}">{e(veri["alt"])}</span>' if veri.get('alt') else '') + '</div>')
    raise SystemExit(f'eger-olsaydin: bilinmeyen sahne tipi "{tip}" (yil, sahne, yakin, soru)')
