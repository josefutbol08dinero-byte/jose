"""Presentador de noticias animado (caricatura original de CurioShock), dibujado con código. Boca según el volumen de la voz, parpadeo."""
from PIL import Image, ImageDraw, ImageFilter
SS = 2
SKIN = (241, 196, 160); SKIN_D = (214, 160, 125); HAIR = (52, 36, 30); SUIT = (28, 40, 72); SUIT_L = (44, 60, 104)
def _base(w=620, h=560):
    W, H = w * SS, h * SS; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = lambda *v: [x * SS for x in v]
    cx = w / 2
    # cuerpo / traje
    d.rounded_rectangle(s(cx - 230, 288, cx + 230, h + 200), 120 * SS, fill=SUIT)
    # camisa y corbata
    d.polygon(s(cx - 62, 290, cx + 62, 290, cx, 420), fill=(245, 246, 250))
    d.polygon(s(cx - 16, 312, cx + 16, 312, cx + 24, 440, cx, 470, cx - 24, 440), fill=(205, 30, 45))
    d.polygon(s(cx - 18, 296, cx + 18, 296, cx + 12, 318, cx - 12, 318), fill=(180, 22, 36))
    # solapas
    d.polygon(s(cx - 120, 290, cx - 62, 290, cx - 8, 440, cx - 70, 380, cx - 95, 340), fill=SUIT_L)
    d.polygon(s(cx + 120, 290, cx + 62, 290, cx + 8, 440, cx + 70, 380, cx + 95, 340), fill=SUIT_L)
    # micro de solapa
    d.ellipse(s(cx - 92, 352, cx - 74, 370), fill=(20, 20, 22))
    # cuello
    d.rounded_rectangle(s(cx - 46, 210, cx + 46, 300), 20 * SS, fill=SKIN_D)
    return im
def _head(w=620):
    W = w * SS; im = Image.new('RGBA', (W, 330 * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = lambda *v: [x * SS for x in v]; cx = w / 2
    d.ellipse(s(cx - 122, 112, cx - 88, 170), fill=SKIN_D); d.ellipse(s(cx + 88, 112, cx + 122, 170), fill=SKIN_D)   # orejas
    d.rounded_rectangle(s(cx - 104, 40, cx + 104, 262), 95 * SS, fill=SKIN)                                            # cara
    # pelo
    d.chord(s(cx - 114, 12, cx + 114, 170), 180, 360, fill=HAIR)
    d.rectangle(s(cx - 114, 88, cx - 98, 140), fill=HAIR); d.rectangle(s(cx + 98, 88, cx + 114, 128), fill=HAIR)
    d.polygon(s(cx - 114, 92, cx - 40, 92, cx + 10, 118, cx + 30, 92, cx + 114, 92, cx + 114, 70, cx - 114, 70), fill=HAIR)
    d.arc(s(cx - 70, 26, cx + 60, 110), 200, 290, fill=(92, 68, 58), width=6 * SS)
    # cejas
    d.rounded_rectangle(s(cx - 72, 112, cx - 26, 122), 5 * SS, fill=HAIR); d.rounded_rectangle(s(cx + 26, 112, cx + 72, 122), 5 * SS, fill=HAIR)
    # nariz
    d.ellipse(s(cx - 14, 168, cx + 14, 192), fill=SKIN_D)
    # mejillas
    d.ellipse(s(cx - 86, 180, cx - 54, 200), fill=(240, 160, 140)); d.ellipse(s(cx + 54, 180, cx + 86, 200), fill=(240, 160, 140))
    return im
def _eyes(d, cx, blink, s):
    for ex in (cx - 48, cx + 48):
        if blink: d.rounded_rectangle(s(ex - 17, 146, ex + 17, 150), 2 * SS, fill=(40, 30, 28))
        else:
            d.ellipse(s(ex - 18, 130, ex + 18, 166), fill=(255, 255, 255)); d.ellipse(s(ex - 10, 137, ex + 10, 161), fill=(52, 36, 28))
            d.ellipse(s(ex - 4, 141, ex + 2, 147), fill=(255, 255, 255))
def _mouth(d, cx, o, s):
    if o < .12:
        d.arc(s(cx - 30, 196, cx + 30, 226), 20, 160, fill=(120, 40, 40), width=5 * SS); return
    h = 8 + 34 * o; w = 30 + 6 * o
    d.rounded_rectangle(s(cx - w, 210 - h * .35, cx + w, 210 + h * .65), int(min(h, 2 * w) / 2 * SS), fill=(110, 30, 36))
    d.rectangle(s(cx - w * .7, 210 - h * .35, cx + w * .7, 210 - h * .35 + 7), fill=(255, 255, 255))
    if o > .45: d.ellipse(s(cx - w * .5, 210 + h * .3, cx + w * .5, 210 + h * .65), fill=(220, 90, 100))
_B = _H = None
def frame(open_, blink, tilt=0.0, bob=0.0, w=620, h=560):
    global _B, _H
    if _B is None: _B, _H = _base(w, h), _head(w)
    hd = _H.copy(); d = ImageDraw.Draw(hd); s = lambda *v: [x * SS for x in v]
    _eyes(d, w / 2, blink, s); _mouth(d, w / 2, open_, s)
    hd = hd.rotate(tilt, resample=Image.BICUBIC, center=(w * SS / 2, 250 * SS))
    im = _B.copy(); im.alpha_composite(hd, (0, int(bob * SS)))
    return im.resize((w, h), Image.LANCZOS)
if __name__ == '__main__':
    row = Image.new('RGBA', (620 * 3, 560), (120, 140, 170, 255))
    for k, o in enumerate((0, .5, 1)): row.alpha_composite(frame(o, k == 2, tilt=(k - 1) * 3), (620 * k, 0))
    row.convert('RGB').save('/tmp/claude-0/s/975350103828/scratchpad/anchor.jpg')
