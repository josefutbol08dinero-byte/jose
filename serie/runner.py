"""Ejecutor genérico:  cd vN_xxx && python3 ../runner.py preview|render   (usa scenes.SCENES del video)"""
import sys, os, subprocess, time
sys.path[:0] = ['/home/user/jose/serie', '/home/user/jose/tiktok_catedral', '/home/user/jose/tiktok_escobar_ratas', os.getcwd()]
import render_hq as RQ
from render_hq import *
import render_cat                       # primitivas compartidas (papel, chips, etc.)
import scenes
RQ.KEY.update(getattr(scenes, 'KEYS', set()))
def _scene_at(t):
    for i in range(len(START) - 1, -1, -1):
        if t >= START[i]: return i
    return 0
RQ.scene_at = _scene_at; RQ.SCENES = scenes.SCENES
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    if mode == 'preview':
        os.makedirs('preview', exist_ok=True); n_sc = len(scenes.SCENES); picks = []
        frac = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
        for i in range(n_sc): picks.append(int(START[i] * FPS) + int(min(DURS[i] * frac, DURS[i] - 0.4) * FPS))
        cols = 6; rows = (n_sc + cols - 1) // cols; sheet = Image.new('RGB', (240 * cols, 427 * rows)); t0 = time.time()
        for k, n in enumerate(picks):
            try: im = Image.frombytes('RGB', (W, H), RQ.frame(n))
            except Exception as e:
                import traceback; print('ERR escena', k + 1, e); traceback.print_exc(limit=-3); continue
            im.save(f'preview/e{k + 1}.png'); sheet.paste(im.resize((240, 427)), ((k % cols) * 240, (k // cols) * 427))
        sheet.save('preview/sheet.png'); print('ok', round((time.time() - t0) / n_sc, 2), 's/frame', NFR, 'frames', round(TOTAL, 1), 's', 'escenas', n_sc, 'segs', len(DURS))
    elif mode == 'check':        # prueba de errores en todos los fotogramas (cada 9)
        import traceback; bad = 0
        for n in range(0, NFR, 9):
            try: RQ.frame(n)
            except Exception as e:
                print('fallo', n, repr(e)); traceback.print_exc(limit=-3); bad += 1
                if bad > 3: break
        print('check listo, errores:', bad)
    else:
        from multiprocessing import Pool
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', 'video_silent.mp4'], stdin=subprocess.PIPE)
        with Pool(4) as p:
            for k, b in enumerate(p.imap(RQ.frame, range(NFR), chunksize=4)):
                ff.stdin.write(b)
                if k % 300 == 0: print(k, '/', NFR, flush=True)
        ff.stdin.close(); ff.wait()
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'video_silent.mp4', '-i', 'audio_mix.m4a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-pix_fmt', 'yuv420p',
                        '-c:a', 'copy', '-movflags', '+faststart', '-shortest', 'final.mp4'], check=True)
        print('video listo')
