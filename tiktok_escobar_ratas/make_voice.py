"""Voz de esqueleto con tiempos exactos por palabra (espeak-ng + ffmpeg). Sin servicios de pago."""
import ctypes, json, subprocess, wave, array
segs = json.load(open('narracion.json'))
lib = ctypes.CDLL('libespeak-ng.so.1')
class EV(ctypes.Structure):
    _fields_ = [('type', ctypes.c_int), ('uid', ctypes.c_uint), ('text_position', ctypes.c_int),
                ('length', ctypes.c_int), ('audio_position', ctypes.c_int), ('sample', ctypes.c_int),
                ('user_data', ctypes.c_void_p), ('id', ctypes.c_char * 8)]
CB = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.POINTER(EV))
lib.espeak_Initialize.restype = ctypes.c_int
sr = lib.espeak_Initialize(1, 0, None, 0)          # 1 = retrieval (callback)
lib.espeak_SetVoiceByName(b'es-419')
lib.espeak_SetParameter(1, 132, 0)                 # rate
lib.espeak_SetParameter(3, 18, 0)                  # pitch
samples, words = [], []
def cb(wav, n, ev):
    if wav and n > 0: samples.extend(wav[i] for i in range(n))
    i = 0
    while ev[i].type != 0:
        if ev[i].type == 1: words.append((ev[i].text_position, ev[i].length, ev[i].audio_position))
        i += 1
    return 0
cbf = CB(cb); lib.espeak_SetSynthCallback(cbf)
durs, timing = [], []
for k, t in enumerate(segs):
    samples.clear(); words.clear()
    b = t.encode('utf-8')
    lib.espeak_Synth(b, len(b) + 1, 0, 1, 0, 1, None, None); lib.espeak_Synchronize()
    raw = f'audio/raw_{k}.wav'
    with wave.open(raw, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(array.array('h', samples).tobytes())
    out = f'audio/seg_{k}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af',
        'asetrate=%d*0.72,aresample=44100,atempo=1.39,'
        'acrusher=bits=10:mode=log:aa=1:mix=0.25,'
        'equalizer=f=140:t=q:w=1:g=6,equalizer=f=3500:t=q:w=1:g=-6,'
        'aecho=0.8:0.6:55|110:0.35|0.2,acompressor=threshold=-18dB:ratio=3,volume=2.2' % sr, out], check=True)
    with wave.open(out) as w: durs.append(w.getnframes() / w.getframerate())
    # text_position es 1-based en caracteres
    ws = []
    for tp, ln, ap in words:
        ws.append({'w': t[tp-1:tp-1+ln] if ln else '', 't': ap/1000.0*0.999})
    timing.append(ws)
json.dump({'durs': durs, 'words': timing}, open('audio/timing.json','w'), ensure_ascii=False, indent=1)
print([round(d,2) for d in durs], round(sum(durs),1)); print(timing[0])
