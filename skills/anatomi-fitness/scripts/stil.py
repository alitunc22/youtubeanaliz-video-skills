"""anatomi-fitness tarzı: mavi-gri zemin, gri kaslı anatomi figürü, kırmızıyla yanıp sönen kas grubu,
bantlı polaroid karşılaştırma kartları, el yazısı etiketler.

Sahne tipleri: baslik, figur, karsilastir, liste, sayac. Ayrıntı: references/STYLE.md
"""
import html

AD = 'anatomi-fitness'
ZEMIN = '#BECAD0'
FONTLAR = [('Nunito', 900, 'nunito-900.woff2'), ('Caveat', 700, 'caveat-700.woff2')]

R = {  # karelerden ölçülen palet
    'zemin': '#BECAD0', 'panel': '#E8FAF9', 'gri1': '#767779', 'gri2': '#5C5B5C', 'gri3': '#393839',
    'kontur': '#101010', 'bant': '#F3D8B0', 'acik': '#9EA3A4', 'kirmizi': '#D64541', 'beyaz': '#FFFFFF',
    'yesil': '#3C8D5A',
}
K = f'stroke="{R["kontur"]}" stroke-width="3" stroke-linejoin="round"'

CSS = """
#ID{position:absolute;inset:0;container-type:size;background:#BECAD0;color:#101010;font-family:'Nunito',sans-serif;overflow:hidden}
#ID svg *{transform-box:fill-box;transform-origin:center}
#ID .el{font-family:'Caveat',cursive;font-weight:700}
#ID .baslik{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3cqh;text-align:center;padding:0 8cqw}
#ID .baslik b{font-weight:900;font-size:11cqh;line-height:1.02;letter-spacing:-.01em}
#ID .baslik .cizgi{width:40cqw;height:2.2cqh}
#ID .vurgu{color:#D64541}
#ID .sahne{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:4cqw}
#ID .figur{height:92cqh;width:auto}
#ID .etiket{display:flex;flex-direction:column;gap:1cqh;max-width:42cqw}
#ID .etiket .el{font-size:9cqh;line-height:1}
#ID .etiket .not{font-size:4.6cqh;font-weight:900;color:#393839}
#ID .kartlar{display:flex;gap:6cqw;align-items:center}
#ID .kart{position:relative;background:#FFFFFF;border:.4cqh solid #101010;padding:2cqh 2cqh 0;display:flex;flex-direction:column;align-items:center}
#ID .kart .ic{background:#E8FAF9;width:40cqh;height:52cqh;display:flex;align-items:flex-end;justify-content:center;overflow:hidden;border:.3cqh solid #101010}
#ID .kart .ic svg{height:100%}
#ID .kart .el{font-size:6cqh;padding:1cqh 0 1.6cqh}
#ID .bant{position:absolute;top:-2.4cqh;left:50%;transform:translateX(-50%) rotate(-3deg);width:14cqh;height:4.4cqh;background:#F3D8B0;border:.25cqh solid #101010}
#ID .isaret{position:absolute;right:-3cqh;top:-3cqh;width:9cqh;height:9cqh;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:900;font-size:6cqh;border:.35cqh solid #101010}
#ID .liste{display:flex;flex-direction:column;gap:2.4cqh;min-width:46cqw}
#ID .madde{display:flex;align-items:center;gap:2cqw;background:#E8FAF9;border:.35cqh solid #101010;padding:1.6cqh 2cqw;font-weight:900;font-size:5cqh}
#ID .madde .no{background:#393839;color:#fff;border-radius:50%;width:7cqh;height:7cqh;display:flex;align-items:center;justify-content:center;flex:none}
#ID .madde .set{margin-left:auto;font-family:'Caveat',cursive;font-size:5.6cqh;color:#D64541}
#ID .sayac{font-weight:900;font-size:30cqh;line-height:.9;color:#393839}
@container (orientation: portrait){
  #ID .baslik b{font-size:6cqh} #ID .sahne{flex-direction:column;gap:2cqh}
  #ID .figur{height:58cqh} #ID .etiket{max-width:84cqw;align-items:center;text-align:center}
  #ID .etiket .el{font-size:5.4cqh} #ID .etiket .not{font-size:2.8cqh}
  #ID .kartlar{flex-direction:column;gap:5cqh} #ID .kart .ic{width:26cqh;height:24cqh} #ID .kart .el{font-size:3.6cqh}
  #ID .liste{min-width:86cqw} #ID .madde{font-size:2.8cqh} #ID .madde .no{width:4.4cqh;height:4.4cqh} #ID .madde .set{font-size:3.4cqh}
  #ID .sayac{font-size:16cqh}
}
"""


def e(s):
    return html.escape(str(s))


# Kas grupları: ad -> [(svg öğesi şablonu)], figür 400x900 görünümde, önden.
def kaslar(boyun=1.0, kutle=1.0):
    bx = 34 * boyun
    k = kutle
    return {
        'boyun': [f'<path d="M{200 - bx} 120 L{200 - bx * 1.1} 168 L{200 + bx * 1.1} 168 L{200 + bx} 120 Z"/>'],
        'trapez': [f'<path d="M{200 - bx * 1.1} 150 L{120 - 10 * k} 190 L{200 - bx} 172 Z"/>',
                   f'<path d="M{200 + bx * 1.1} 150 L{280 + 10 * k} 190 L{200 + bx} 172 Z"/>'],
        'omuz': [f'<ellipse cx="{112 - 8 * k}" cy="212" rx="{36 * k}" ry="40"/>', f'<ellipse cx="{288 + 8 * k}" cy="212" rx="{36 * k}" ry="40"/>'],
        'gogus': [f'<path d="M200 182 L{136 - 6 * k} 196 Q{132 - 6 * k} 262 196 270 Z"/>',
                  f'<path d="M200 182 L{264 + 6 * k} 196 Q{268 + 6 * k} 262 204 270 Z"/>'],
        'kol': [f'<ellipse cx="{98 - 10 * k}" cy="300" rx="{26 * k}" ry="58"/>', f'<ellipse cx="{302 + 10 * k}" cy="300" rx="{26 * k}" ry="58"/>'],
        'onkol': [f'<path d="M{80 - 10 * k} 352 L{76 - 6 * k} 460 L{102} 462 L{118 - 4 * k} 352 Z"/>',
                  f'<path d="M{320 + 10 * k} 352 L{324 + 6 * k} 460 L{298} 462 L{282 + 4 * k} 352 Z"/>'],
        'karin': [f'<rect x="{172 + c * 30}" y="{280 + r * 44}" width="26" height="38" rx="9"/>' for r in range(3) for c in range(2)],
        'yan': [f'<path d="M150 280 L166 282 L166 410 L146 400 Z"/>', f'<path d="M250 280 L234 282 L234 410 L254 400 Z"/>'],
        'bacak': [f'<path d="M150 430 Q{132 - 8 * k} 560 160 650 L196 650 L198 440 Z"/>',
                  f'<path d="M250 430 Q{268 + 8 * k} 560 240 650 L204 650 L202 440 Z"/>'],
        'baldir': [f'<ellipse cx="164" cy="740" rx="{22 * k}" ry="62"/>', f'<ellipse cx="236" cy="740" rx="{22 * k}" ry="62"/>'],
    }


def figur_svg(vurgu=(), w=0, boyun=1.0, kutle=1.0, sinif='figur', kirp=None):
    """Gri anatomi figürü; vurgulanan gruplar kırmızı ve yanıp söner."""
    g = kaslar(boyun, kutle)
    taban = (f'<ellipse cx="200" cy="80" rx="46" ry="56" fill="{R["gri3"]}" {K}/>'
             f'<path d="M172 70 L196 80 L192 88 Z" fill="#fff"/><path d="M228 70 L204 80 L208 88 Z" fill="#fff"/>'
             f'<path d="M{120 - 10 * kutle} 190 Q200 160 {280 + 10 * kutle} 190 L262 430 L138 430 Z" fill="{R["gri2"]}" {K}/>'
             f'<path d="M138 430 L262 430 L252 900 L212 900 L200 470 L188 900 L148 900 Z" fill="{R["gri2"]}" {K}/>'
             f'<path d="M{86 - 10 * kutle} 230 L{60 - 10 * kutle} 470 L104 470 L{126} 240 Z" fill="{R["gri2"]}" {K}/>'
             f'<path d="M{314 + 10 * kutle} 230 L{340 + 10 * kutle} 470 L296 470 L{274} 240 Z" fill="{R["gri2"]}" {K}/>')
    parcalar = ''
    for ad, ogeler in g.items():
        renk = R['gri1'] if ad not in vurgu else R['kirmizi']
        ekst = f' data-vurgu="1" data-w="{w}"' if ad in vurgu else ''
        parcalar += f'<g fill="{renk}" {K}{ekst}>{"".join(ogeler)}</g>'
    vb = kirp or '0 0 400 910'
    return f'<svg class="{sinif}" viewBox="{vb}" preserveAspectRatio="xMidYMax meet">{taban}{parcalar}</svg>'


def sahne(tip, veri, s, ctx):
    if tip == 'baslik':
        satir = e(veri.get('yazi', s.get('metin', '')))
        vurgu = veri.get('vurgu')
        if vurgu:
            satir = satir.replace(e(vurgu), f'<span class="vurgu">{e(vurgu)}</span>', 1)
        return (f'<div class="baslik"><b data-fx="up" data-w="0">{satir}</b>'
                f'<svg class="cizgi" viewBox="0 0 400 20" data-ciz="0.7" data-w="{ctx.w(0.3)}"><path d="M5 12 Q100 2 200 10 T395 8" '
                f'fill="none" stroke="{R["kirmizi"]}" stroke-width="7" stroke-linecap="round"/></svg>'
                + (f'<div class="el" style="font-size:7cqh" data-fx="fade" data-w="{ctx.w(0.5)}">{e(veri["alt"])}</div>' if veri.get('alt') else '')
                + '</div>')
    if tip == 'figur':
        vurgu = veri.get('vurgu', [])
        w = ctx.w(veri.get('an', 0.2))
        etiket = (f'<div class="etiket"><div class="el" data-fx="right" data-w="{w}">{e(veri.get("etiket", ""))}</div>'
                  + (f'<div class="not" data-fx="fade" data-w="{ctx.w(veri.get("not_an", 0.55))}">{e(veri["not"])}</div>' if veri.get('not') else '')
                  + '</div>')
        return (f'<div class="sahne"><div data-fx="up" data-w="0">{figur_svg(vurgu, w, veri.get("boyun", 1.0), veri.get("kutle", 1.0))}</div>'
                f'{etiket}</div>')
    if tip == 'karsilastir':
        kartlar = []
        for j, taraf in enumerate(('sol', 'sag')):
            v = veri.get(taraf, {})
            w = ctx.w(v.get('an', 0.1 if j == 0 else 0.5))
            isaret = {'x': ('✕', R['kirmizi']), 'tik': ('✓', R['yesil'])}.get(v.get('isaret'))
            isa = (f'<div class="isaret" data-fx="pop" data-w="{w}" data-d="0.8" style="background:{isaret[1]}">{isaret[0]}</div>'
                   if isaret else '')
            kartlar.append(f'<div class="kart" data-fx="drop" data-w="{w}"><div class="bant"></div>{isa}'
                           f'<div class="ic">{figur_svg(v.get("vurgu", []), w, v.get("boyun", 1.0), v.get("kutle", 1.0), "", "70 10 260 430")}</div>'
                           f'<div class="el">{e(v.get("yazi", ""))}</div></div>')
        return f'<div class="sahne"><div class="kartlar">{"".join(kartlar)}</div></div>'
    if tip == 'liste':
        maddeler = veri.get('maddeler', [])
        satir = ''.join(f'<div class="madde" data-fx="left" data-w="{ctx.w(m.get("an", (j + 0.3) / (len(maddeler) + 0.3)))}">'
                        f'<span class="no">{j + 1}</span><span>{e(m.get("yazi", ""))}</span>'
                        + (f'<span class="set">{e(m["set"])}</span>' if m.get('set') else '') + '</div>'
                        for j, m in enumerate(maddeler))
        fig = figur_svg(veri.get('vurgu', []), ctx.w(0), sinif='figur') if veri.get('figur', True) else ''
        return f'<div class="sahne"><div data-fx="up" data-w="0">{fig}</div><div class="liste">{satir}</div></div>'
    if tip == 'sayac':
        w = ctx.w(veri.get('an', 0))
        return (f'<div class="baslik"><div class="sayac" data-say="{int(veri.get("sayi", 0))}" data-son="{e(veri.get("son", ""))}" '
                f'data-w="{w}">0</div><div class="el" style="font-size:8cqh" data-fx="up" data-w="{w}" data-d="0.4">{e(veri.get("yazi", ""))}</div></div>')
    raise SystemExit(f'anatomi-fitness: bilinmeyen sahne tipi "{tip}" (baslik, figur, karsilastir, liste, sayac)')
