"""eskiz-anlatim tarzı: beyaz kâğıt, kalemle çizilip renkli kurşun kalemle boyanan çizimler, el yazısı büyük harf.

Sahne tipleri: baslik, cizim, ikili, liste, buyuk. Ayrıntı: references/STYLE.md
"""
import html

AD = 'eskiz-anlatim'
ZEMIN = '#FEFEFE'
FONTLAR = [('Patrick Hand', 400, 'patrick-hand-400.woff2')]

RENK = {  # karelerden ölçülen palet (references/STYLE.md)
    'murekkep': '#2B292A', 'pas': '#DA6B46', 'kahve': '#85463A', 'lacivert': '#2C5468',
    'mavi': '#4684A9', 'gri': '#8D8E8D', 'acik': '#CCCCC5', 'sari': '#E2A83E',
}
BASLIK_RENK = ['lacivert', 'pas', 'kahve', 'mavi']

CSS = """
#ID{position:absolute;inset:0;container-type:size;background:#FEFEFE;color:#2B292A;font-family:'Patrick Hand',sans-serif;overflow:hidden}
#ID svg *{transform-box:fill-box;transform-origin:center}
#ID .orta{position:absolute;inset:6cqh 6cqw;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3cqh;text-align:center}
#ID .harf{text-transform:uppercase;letter-spacing:.04em;line-height:1.05}
#ID .k{display:inline-block;margin:0 .18em}
#ID .yazi{font-size:7.2cqh}
#ID .dev{font-size:24cqh;line-height:.9}
#ID .baslik{font-size:11cqh}
#ID .cizim{width:min(62cqh,70cqw);height:min(62cqh,70cqw)}
#ID .ikili{display:flex;gap:8cqw;align-items:flex-end;justify-content:center}
#ID .ikili .hucre{display:flex;flex-direction:column;align-items:center;gap:2cqh;position:relative}
#ID .ikili .cizim{width:min(46cqh,38cqw);height:min(46cqh,38cqw)}
#ID .isaret{position:absolute;right:-2cqw;top:-2cqh;width:12cqh;height:12cqh}
#ID .liste{display:flex;flex-direction:column;gap:3cqh;align-items:flex-start;text-align:left}
#ID .madde{display:flex;align-items:center;gap:3cqw;font-size:6.4cqh}
#ID .madde .cizim{width:13cqh;height:13cqh}
#ID .no{color:#DA6B46;min-width:1.2em}
@container (orientation: portrait){
  #ID .yazi{font-size:4.2cqh} #ID .baslik{font-size:6.4cqh} #ID .dev{font-size:13cqh}
  #ID .cizim{width:80cqw;height:80cqw}
  #ID .ikili{flex-direction:column;gap:4cqh} #ID .ikili .cizim{width:52cqw;height:52cqw}
  #ID .madde{font-size:4cqh} #ID .madde .cizim{width:9cqh;height:9cqh}
}
"""

# İkonlar: 200x200 görünüm. Her öğe (çizgi yolu, dolgu rengi ya da None). Çizgi her zaman mürekkep.
IKON = {
    'ates': [
        ('M100 30 C120 60 150 80 140 125 C134 152 116 165 100 165 C80 165 60 150 60 122 C60 95 82 84 86 60 C96 78 100 50 100 30 Z', 'pas'),
        ('M100 95 C112 112 122 122 118 140 C114 154 106 160 100 160 C90 160 82 150 84 136 C86 122 96 116 100 95 Z', 'sari'),
        ('M45 172 L155 150', None), ('M45 150 L155 172', None),
    ],
    'ev': [
        ('M45 95 L100 45 L155 95', 'pas'), ('M58 90 L58 165 L142 165 L142 90', 'acik'),
        ('M90 165 L90 125 L112 125 L112 165', 'kahve'), ('M66 104 L84 104 L84 122 L66 122 Z', 'mavi'),
        ('M120 104 L136 104 L136 122 L120 122 Z', 'mavi'),
    ],
    'insan': [
        ('M100 38 m-20 0 a20 22 0 1 0 40 0 a20 22 0 1 0 -40 0', 'acik'),
        ('M74 72 C78 64 122 64 126 72 L132 128 L68 128 Z', 'lacivert'),
        ('M74 76 L56 120', None), ('M126 76 L144 120', None),
        ('M82 128 L80 175', None), ('M118 128 L120 175', None),
    ],
    'termometre': [
        ('M88 40 C88 28 112 28 112 40 L112 120 C126 128 128 160 100 165 C72 160 74 128 88 120 Z', 'acik'),
        ('M100 70 L100 140', 'pas'), ('M100 145 m-12 0 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0', 'pas'),
        ('M118 60 L128 60', None), ('M118 80 L128 80', None), ('M118 100 L128 100', None),
    ],
    'kar': [
        ('M100 30 L100 170', None), ('M40 65 L160 135', None), ('M40 135 L160 65', None),
        ('M88 42 L100 54 L112 42', None), ('M88 158 L100 146 L112 158', None),
        ('M100 100 m-14 0 a14 14 0 1 0 28 0 a14 14 0 1 0 -28 0', 'mavi'),
    ],
    'su': [('M100 30 C120 70 145 95 145 125 C145 152 125 170 100 170 C75 170 55 152 55 125 C55 95 80 70 100 30 Z', 'mavi'),
           ('M78 128 C78 142 88 152 100 154', None)],
    'cadir': [('M30 165 L100 45 L170 165 Z', 'kahve'), ('M100 45 L100 165', None), ('M100 165 L80 120 L100 100 L120 120 Z', 'murekkep'),
              ('M20 168 L180 168', None)],
    'ampul': [('M100 30 C135 30 150 58 145 85 C140 108 122 118 120 135 L80 135 C78 118 60 108 55 85 C50 58 65 30 100 30 Z', 'sari'),
              ('M82 145 L118 145', None), ('M86 157 L114 157', None), ('M92 168 L108 168', None)],
    'kalp': [('M100 165 C60 135 30 110 32 78 C34 50 70 40 100 72 C130 40 166 50 168 78 C170 110 140 135 100 165 Z', 'pas')],
    'canta': [('M58 70 C58 50 142 50 142 70 L148 165 L52 165 Z', 'lacivert'), ('M80 70 C80 40 120 40 120 70', None),
              ('M70 110 L130 110 L130 140 L70 140 Z', 'mavi')],
    'uyari': [('M100 30 L172 160 L28 160 Z', 'sari'), ('M100 75 L100 120', None),
              ('M100 140 m-5 0 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0', 'murekkep')],
    'cop': [('M55 70 L145 70 L135 170 L65 170 Z', 'pas'), ('M48 60 L152 60 L152 72 L48 72 Z', 'kahve'),
            ('M85 90 L88 150', None), ('M115 90 L112 150', None)],
    'ok': [('M30 100 L160 100', None), ('M125 65 L165 100 L125 135', None)],
}
ISARET = {
    'x': '<path d="M20 20 L80 80 M80 20 L20 80" stroke="#DA6B46" stroke-width="12" stroke-linecap="round" fill="none"/>',
    'tik': '<path d="M15 55 L40 80 L88 22" stroke="#2C5468" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>',
}


def e(s):
    return html.escape(str(s))


def filtreler(cid):
    return (f'<svg width="0" height="0" style="position:absolute"><defs>'
            f'<filter id="{cid}-el"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="3.5"/></filter>'
            + ''.join(f'<pattern id="{cid}-t-{k}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
                      f'<rect width="9" height="9" fill="{v}" fill-opacity="0.38"/><line x1="0" y1="0" x2="0" y2="9" stroke="{v}" stroke-width="4.5" stroke-opacity="0.9"/></pattern>'
                      for k, v in RENK.items())
            + '</defs></svg>')


def cizim_svg(ctx, ikon, w, sinif='cizim', sure=1.4, ozel=None):
    """Önce kalem çizgisi (data-ciz), sonra renkli kalem dolgusu (data-boya)."""
    cid = f's{ctx.no:02d}'
    parcalar = IKON.get(ikon, IKON['uyari']) if not ozel else ozel
    dolgu = ''.join(f'<path d="{d}" fill="url(#{cid}-t-{r})" stroke="none"/>' for d, r in parcalar if r)
    cizgi = ''.join(f'<path d="{d}" fill="none" stroke="{RENK["murekkep"]}" stroke-width="4.2" '
                    f'stroke-linecap="round" stroke-linejoin="round"/>' for d, _ in parcalar)
    return (f'<svg class="{sinif}" viewBox="0 0 200 200" style="filter:url(#{cid}-el)">'
            f'<g data-boya="{sure * 0.8:.2f}" data-w="{w}">{dolgu}</g>'
            f'<g data-ciz="{sure}" data-w="{w}">{cizgi}</g></svg>')


def kelimeli(ctx, metin, sinif='yazi', renkli=False, bas=0):
    """Yazının her kelimesi anlatımda söylendiği anda belirir (bulunamazsa sırayla)."""
    kelimeler = str(metin).split()
    parcalar = []
    for i, (k, w) in enumerate(zip(kelimeler, ctx.sirali(kelimeler, bas))):
        stil = f' style="color:{RENK[BASLIK_RENK[i % len(BASLIK_RENK)]]}"' if renkli else ''
        parcalar.append(f'<span class="k" data-fx="fade" data-w="{w}"{stil}>{e(k)}</span>')
    return f'<div class="harf {sinif}">{" ".join(parcalar)}</div>'


def sahne(tip, veri, s, ctx):
    cid = f's{ctx.no:02d}'
    ust = filtreler(cid)
    if tip == 'baslik':
        # Başlık kartı hemen görünür: kelimeler sahne başında kısa aralıklarla yazılır
        satirlar = veri.get('satirlar') or [s.get('metin', '')]
        sira, icerik = 0, ''
        for x in satirlar:
            kel = []
            for k in str(x).split():
                renk = RENK[BASLIK_RENK[sira % len(BASLIK_RENK)]] if veri.get('renkli', True) else RENK['murekkep']
                kel.append(f'<span class="k" data-fx="fade" data-w="0" data-d="{0.15 + sira * 0.22:.2f}" style="color:{renk}">{e(k)}</span>')
                sira += 1
            icerik += f'<div class="harf baslik">{" ".join(kel)}</div>'
        return ust + f'<div class="orta">{icerik}</div>'
    if tip == 'cizim':
        w = ctx.w(veri.get('an', 0))
        ciz = cizim_svg(ctx, veri.get('ikon', 'uyari'), w, ozel=veri.get('ozel'))
        yazi = kelimeli(ctx, veri['yazi'], bas=w) if veri.get('yazi') else ''
        return ust + (f'<div class="orta">{yazi}{ciz}</div>' if veri.get('konum', 'ust') == 'ust'
                      else f'<div class="orta">{ciz}{yazi}</div>')
    if tip == 'ikili':
        hucreler = []
        for j, taraf in enumerate(('sol', 'sag')):
            v = veri.get(taraf, {})
            w = ctx.w(v.get('an', 0.0 if j == 0 else 0.5))
            isaret = v.get('isaret')
            isa = (f'<svg class="isaret" viewBox="0 0 100 100" data-fx="pop" data-w="{w}" data-d="1.4">{ISARET[isaret]}</svg>'
                   if isaret in ISARET else '')
            hucreler.append(f'<div class="hucre">{cizim_svg(ctx, v.get("ikon", "uyari"), w)}{isa}'
                            f'{kelimeli(ctx, v.get("yazi", ""), bas=w)}</div>')
        return ust + f'<div class="orta"><div class="ikili">{"".join(hucreler)}</div></div>'
    if tip == 'liste':
        maddeler = veri.get('maddeler', [])
        b = kelimeli(ctx, veri['baslik'], 'baslik', renkli=True) if veri.get('baslik') else ''
        satir = []
        for j, m in enumerate(maddeler):
            w = ctx.w(m.get('an', (j + 0.5) / (len(maddeler) + 0.5)))
            satir.append(f'<div class="madde" data-fx="left" data-w="{w}"><span class="no">{j + 1}.</span>'
                         f'{cizim_svg(ctx, m.get("ikon", "ok"), w, sure=0.8)}<span class="harf">{e(m.get("yazi", ""))}</span></div>')
        return ust + f'<div class="orta">{b}<div class="liste">{"".join(satir)}</div></div>'
    if tip == 'buyuk':
        renk = RENK.get(veri.get('renk', 'pas'), RENK['pas'])
        return ust + (f'<div class="orta"><div class="harf dev" data-fx="pop" data-w="{ctx.w(veri.get("an", 0))}" '
                      f'style="color:{renk}">{e(veri.get("yazi", ""))}</div>'
                      + (kelimeli(ctx, veri['alt'], bas=ctx.w(0.4)) if veri.get('alt') else '') + '</div>')
    raise SystemExit(f'eskiz-anlatim: bilinmeyen sahne tipi "{tip}" (baslik, cizim, ikili, liste, buyuk)')
