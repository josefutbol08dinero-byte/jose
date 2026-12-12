"""Narradores de caricatura dibujados con código (cuerpo de palitos, cabeza grande).
sprite(nombre, boca, ojos) -> RGBA 400x980; la cabeza queda arriba a la izquierda (centro ~ x155, y250).
boca: 0 cerrada, 1 media, 2 abierta · ojos: 0 abiertos, 1 cerrados.
Personajes: 'gorra' (chico con gorra roja al revés y sudadera naranja),
            'comadre' (señora con moño, aretes y suéter rosado),
            'barba' (calvo con barba negra, gafas oscuras y camiseta negra)."""
from PIL import Image, ImageDraw

SW, SH = 400, 980; S = 3; OX, OY = 40, 80
INK = (22, 22, 26); WHITE = (255, 255, 255)
P = {
    'gorra':   dict(skin=(238, 184, 140), skin_d=(214, 150, 108), body=(240, 120, 40), body_d=(206, 92, 24)),
    'comadre': dict(skin=(232, 176, 136), skin_d=(206, 142, 102), body=(236, 120, 160), body_d=(204, 88, 128)),
    'barba':   dict(skin=(196, 140, 100), skin_d=(166, 110, 74), body=(40, 40, 46), body_d=(26, 26, 30)),
}
_cache = {}

def sprite(nom='gorra', boca=0, ojos=0):
    k = (nom, boca, ojos)
    if k in _cache: return _cache[k]
    c = P[nom]; im = Image.new('RGBA', (SW * S, SH * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = lambda *v: [(x + (OX if i % 2 == 0 else OY)) * S for i, x in enumerate(v)]
    poly = lambda pts, col: d.polygon([((x + OX) * S, (y + OY) * S) for x, y in pts], fill=col)
    cx, cy, r = 155, 170, 108
    # piernas, cuerpo, brazo, cuello
    d.line(s(120, 560, 112, 905), fill=INK, width=5 * S); d.line(s(185, 560, 196, 905), fill=INK, width=5 * S)
    d.rounded_rectangle(s(40, 300, 268, 590), 34 * S, fill=INK); d.rounded_rectangle(s(46, 306, 262, 584), 30 * S, fill=c['body'])
    d.rounded_rectangle(s(46, 520, 262, 584), 30 * S, fill=c['body_d']); d.rectangle(s(46, 520, 262, 540), fill=c['body'])
    if nom == 'gorra':      # cordones y bolsillo de sudadera
        d.line(s(132, 312, 128, 380), fill=WHITE, width=4 * S); d.line(s(178, 312, 182, 380), fill=WHITE, width=4 * S)
        d.rounded_rectangle(s(92, 430, 216, 500), 14 * S, outline=c['body_d'], width=5 * S)
    if nom == 'comadre':    # collar de perlas
        for j in range(9): x = 110 + j * 11; y = 318 + 10 * (1 - ((j - 4) / 4) ** 2); d.ellipse(s(x - 6, y - 6, x + 6, y + 6), fill=(250, 248, 240))
    if nom == 'barba':      # logo de rayo en la camiseta
        poly([(150, 380), (130, 440), (152, 440), (140, 490), (182, 420), (160, 420), (172, 380)], (250, 210, 40))
    d.line(s(250, 340, 286, 470, 262, 540), fill=INK, width=5 * S, joint='curve')
    d.ellipse(s(248, 528, 276, 556), fill=INK); d.ellipse(s(252, 532, 272, 552), fill=c['skin'])
    d.rectangle(s(126, 262, 180, 312), fill=INK); d.rectangle(s(131, 262, 175, 312), fill=c['skin_d'])
    # pelo de atrás
    if nom == 'comadre':
        d.chord(s(cx - r - 16, cy - r - 4, cx + r + 16, cy + r + 40), 160, 380, fill=INK); d.chord(s(cx - r - 12, cy - r, cx + r + 12, cy + r + 36), 160, 380, fill=(110, 62, 34))
        d.ellipse(s(cx - 48, cy - r - 86, cx + 48, cy - r + 6), fill=INK); d.ellipse(s(cx - 44, cy - r - 82, cx + 44, cy - r + 2), fill=(110, 62, 34))   # moño
    # cara
    d.ellipse(s(cx - r - 4, cy - r + 6, cx + r + 4, cy + r + 14), fill=INK); d.ellipse(s(cx - r, cy - r + 10, cx + r, cy + r + 10), fill=c['skin'])
    # orejas (+ aretes)
    for sx in (-1, 1):
        ex = cx + sx * (r - 2)
        d.ellipse(s(ex - 18, cy - 4, ex + 18, cy + 40), fill=INK); d.ellipse(s(ex - 14, cy, ex + 14, cy + 36), fill=c['skin'])
        if nom == 'comadre': d.ellipse(s(ex - 12, cy + 38, ex + 12, cy + 62), fill=INK); d.ellipse(s(ex - 9, cy + 41, ex + 9, cy + 59), fill=(250, 200, 40))
    if nom == 'comadre':    # flequillo de lado
        poly([(cx - r + 4, cy - 20), (cx - r + 10, cy - 70), (cx - 40, cy - r + 6), (cx + 40, cy - r + 2), (cx + r - 6, cy - 60), (cx + r, cy - 10), (cx + 50, cy - 70), (cx - 30, cy - 52)], (110, 62, 34))
    if nom == 'gorra':      # pelo negro en puntas + gorra roja al revés
        for x in (cx - 90, cx - 60, cx + 70, cx + 96): poly([(x - 18, cy - 50), (x, cy - 92), (x + 18, cy - 50)], (30, 26, 24))
        d.chord(s(cx - r - 8, cy - r - 10, cx + r + 8, cy + 50), 180, 360, fill=INK); d.chord(s(cx - r - 3, cy - r - 5, cx + r + 3, cy + 45), 180, 360, fill=(214, 36, 44))
        d.rectangle(s(cx - r - 8, cy - 26, cx + r + 8, cy - 8), fill=INK); d.rectangle(s(cx - r - 3, cy - 22, cx + r + 3, cy - 12), fill=(176, 24, 32))
        d.rounded_rectangle(s(cx - 34, cy - r - 8, cx + 34, cy - r + 14), 8 * S, fill=INK); d.rounded_rectangle(s(cx - 30, cy - r - 5, cx + 30, cy - r + 10), 6 * S, fill=(176, 24, 32))
        d.ellipse(s(cx - 8, cy - r - 2, cx + 8, cy - r + 10), fill=WHITE)
    if nom == 'barba':      # brillo de la calva + barba
        d.arc(s(cx - 60, cy - r + 20, cx + 10, cy - 40), 200, 300, fill=(240, 200, 170), width=6 * S)
        d.chord(s(cx - r - 4, cy - 40, cx + r + 4, cy + r + 40), 0, 180, fill=INK); d.chord(s(cx - r + 2, cy - 34, cx + r - 2, cy + r + 32), 0, 180, fill=(34, 28, 26))
    # cejas
    for sx in (-1, 1):
        x = cx + sx * 44; br = (30, 26, 24) if nom != 'comadre' else (90, 50, 28)
        d.line(s(x - 26, cy - 36 + (4 if sx > 0 and nom == 'gorra' else 0), x + 26, cy - 40), fill=br, width=9 * S)
    # ojos
    for sx in (-1, 1):
        x = cx + sx * 42; y = cy + 2
        if nom == 'barba': continue
        if ojos: d.line(s(x - 14, y, x + 14, y), fill=INK, width=5 * S)
        else:
            d.ellipse(s(x - 20, y - 20, x + 20, y + 20), fill=INK); d.ellipse(s(x - 16, y - 16, x + 16, y + 16), fill=WHITE)
            d.ellipse(s(x - 9 + sx * 2, y - 8, x + 9 + sx * 2, y + 10), fill=INK); d.ellipse(s(x - 4, y - 6, x + 2, y), fill=WHITE)
            if nom == 'comadre':
                for q in (-14, 0, 14): d.line(s(x + q * .8, y - 22, x + q, y - 30), fill=INK, width=3 * S)   # pestañas
    if nom == 'barba':      # gafas oscuras
        for sx in (-1, 1):
            x = cx + sx * 44; d.rounded_rectangle(s(x - 40, cy - 20, x + 40, cy + 26), 16 * S, fill=INK)
            d.line(s(x - 24, cy - 8, x - 6, cy - 14), fill=(120, 120, 130), width=4 * S)
        d.line(s(cx - 6, cy - 6, cx + 6, cy - 6), fill=INK, width=7 * S)
    # nariz
    d.ellipse(s(cx - 15, cy + 30, cx + 15, cy + 56), fill=INK); d.ellipse(s(cx - 12, cy + 33, cx + 12, cy + 53), fill=c['skin_d'])
    if nom == 'comadre':    # chapitas
        for sx in (-1, 1): d.ellipse(s(cx + sx * 66 - 18, cy + 38, cx + sx * 66 + 18, cy + 60), fill=(240, 140, 140))
    # boca
    my = cy + 84; lip = (196, 40, 70) if nom == 'comadre' else INK
    if boca == 0:
        if nom == 'gorra':
            d.chord(s(cx - 36, my - 22, cx + 36, my + 18), 0, 180, fill=INK); d.chord(s(cx - 30, my - 18, cx + 30, my + 4), 0, 180, fill=WHITE)
        else: d.arc(s(cx - 28, my - 20, cx + 28, my + 10), 20, 160, fill=lip, width=6 * S)
    else:
        h = 14 if boca == 1 else 30
        d.ellipse(s(cx - 28, my - 12, cx + 28, my + h), fill=lip); d.ellipse(s(cx - 24, my - 8, cx + 24, my + h - 4), fill=(60, 14, 20))
        d.ellipse(s(cx - 15, my + h - 14, cx + 15, my + h - 4), fill=(214, 84, 92))
        if nom == 'gorra': d.chord(s(cx - 22, my - 8, cx + 22, my + 6), 180, 360, fill=WHITE)
    if nom == 'barba':      # bigote encima de la boca
        poly([(cx - 46, my - 14), (cx, my - 26), (cx + 46, my - 14), (cx + 30, my - 6), (cx, my - 14), (cx - 30, my - 6)], (34, 28, 26))
    out = im.resize((SW, SH), Image.LANCZOS); _cache[k] = out; return out

if __name__ == '__main__':
    from PIL import ImageFont
    noms = list(P); bg = Image.new('RGBA', ((SW + 20) * len(noms), SH - 300), (12, 16, 20, 255)); d = ImageDraw.Draw(bg)
    f = ImageFont.truetype(__import__('os').path.join(__import__('os').path.dirname(__file__), '../fonts/poppins-800.ttf'), 40)
    for i, n in enumerate(noms):
        bg.alpha_composite(sprite(n, 2 if i == 1 else 0, 0), (i * (SW + 20), -40))
        d.text((i * (SW + 20) + 30, SH - 360), f'{i + 1}', font=f, fill=(255, 220, 40))
    bg.convert('RGB').save('/tmp/claude-0/s/975350103828/scratchpad/personajes.png')
