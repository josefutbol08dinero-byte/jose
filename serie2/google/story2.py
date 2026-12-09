"""Google con el MOTOR NUEVO (rig articulado, lip sync, más cortes y cámara dinámica)."""
import sys; sys.argv = sys.argv[:1] + sys.argv[1:]
from story import *
import story as S0
import rig, kit

rig.set_voice('audio_mix.m4a')
_of = kit.Story.frame
def _frame(s, n):
    rig._T['now'] = n / FPS - VOICE_DELAY if 'VOICE_DELAY' in globals() else n / FPS
    return _of(s, n)
kit.Story.frame = _frame

def cam_on(px, py, z0, z1=None, dx=0, dy=0):
    z1 = z1 or z0; zm = (z0 + z1) / 2
    fx = lambda p, W: min(max((p - W / zm / 2) / (W - W / zm), 0), 1)
    return (z0, z1, fx(px, 720), fx(px + dx, 720), fx(py, 1280), fx(py + dy, 1280))

@elem
def e_actor(cv, x, y, s, a, var=None, keys=(), mood='happy', moods=(), talk=1.0, hop=0.0, lean=0.0, look=0, gest=True, tilt=0.0, sh=True, **k):
    m = mood
    for tt, mm in moods:
        if a >= tt: m = mm
    if sh: cv.ell(x - 95 * s / .5, y + 205 * s / .5, x + 95 * s / .5, y + 235 * s / .5, (0, 0, 0, 80))
    lid = 1.0 if (a + x * .01) % 3.1 < .11 else 0.0
    rig.draw(lambda img, X, Y, sc, rot: put(cv, img, X, Y, sc, 1.0, rot), x, y, s, a, var, keys, m, talk, lid, look, tilt, hop, lean, gest=gest)

@elem
def e_ledbig(cv, x, y, s, a, **k):
    cv.rr(x - 300, y - 120, x + 300, y + 120, 24, (20, 20, 28), (255, 210, 90), 4); lightdot(cv, x, y, 360, (255, 200, 80), .3)
    v = int(542_000_000 * ez(a / 2.2)); ptext(cv, x, y - 20, f'{v:,} $'.replace(',', '.'), 58, GD, shadow=False)
    ptext(cv, x, y + 62, 'GANA GOOGLE CADA DÍA', 26, WHT, shadow=False, w=700)

T0 = 0.0
SEG2 = [list(x) for x in SEG]
SEG2[0] = [
    Sh('campus', [I('bills', n=14, seed=4, avoid=(160, 360), z=-1), I('actor', 260, 880, .5, keys=[(0, 'cheer'), (1.0, 'point')], hop=1.0, mood='happy'),
                  I('title', 360, 1060, t1='USAS GOOGLE GRATIS', t2='Y GANA 500 M$ AL DÍA', t0=-.16, pop=0, sz1=38, sz2=44)], (), (1.25, 1.05, .5, .5, .55, .5), punch=.15, kick=4, tr='cut'),
    Sh('campus', [I('actor', 300, 880, .5, keys=[(0, 'present'), (1.2, 'count')], mood='happy'), I('ledbig', 360, 470, pop=0)], (), cam_on(360, 640, 1.35, 1.2), at='buscador', tr='whip', kick=3),
    Sh('campus', [I('actor', 360, 880, .5, keys=[(0, 'shrug')], mood='calm', look=1), I('kinbig', 360, 470, txt='¿CÓMO?', sz=120, col=WHT, t='Cómo')], (), cam_on(360, 700, 1.9, 1.6), at='quinientos', tr='slam', punch=.2),
]
SEG2[1] = [
    Sh('living', [I('actor', 360, 880, .5, keys=[(0, 'phone'), (.45, 'shrug')], mood='calm'), I('stamp2', 360, 440, text='TÚ NO ERES EL CLIENTE', size=40, t=.55)], (), cam_on(360, 650, 1.6, 1.3), tr='zoom', kick=4),
    Sh('living', [I('companies', pop=0), I('actor', 360, 900, .46, keys=[(0, 'both')], mood='happy'), I('pill', 360, 1180, txt='LOS CLIENTES SON LAS EMPRESAS', col=GD, sz=24)], (), cam_on(360, 640, 1.05, 1.15), at='empresas', tr='whip'),
    Sh('living', [I('actor', 360, 880, .5, keys=[(0, 'point')], mood='happy', lean=.4)], (), cam_on(400, 560, 2.0, 1.75), at='aparecer', tr='cut', punch=.12),
]
if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        RQ.KEY.update(KEYS)
        def _scene_at(t):
            for i in range(len(START) - 1, -1, -1):
                if t >= START[i]: return i
            return 0
        RQ.scene_at = _scene_at
        ST = kit.Story(SEG2); n1 = int(START[2] * FPS)
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{RQ.OW}x{RQ.OH}', '-r', str(FPS), '-i', '-', '-ss', '0', '-i', 'audio_mix.m4a',
                               '-t', str(START[2]), '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', 'prueba_motor.mp4'], stdin=subprocess.PIPE)
        from multiprocessing import Pool
        kit._ST = ST
        with Pool(4) as p:
            for b in p.imap(kit._frame_mp, range(n1), chunksize=4): ff.stdin.write(b)
        ff.stdin.close(); ff.wait(); print('prueba lista', n1)
    elif sys.argv[1:2] == ['f']:
        RQ.KEY.update(KEYS); RQ.scene_at = lambda t: max(i for i in range(len(START)) if START[i] <= t)
        ST = kit.Story(SEG2)
        for n in map(int, sys.argv[2:]): Image.frombytes('RGB', (RQ.OW, RQ.OH), ST.frame(n)).save(f'preview/n{n}.png')
    else: run(SEG2, KEYS)
