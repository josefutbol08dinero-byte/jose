"""Fish Audio con velocidad ajustable (SPEED) y voz elegible (VOICE). La clave la inyecta el proxy: no está en el código."""
import json, subprocess, sys, os
VOICE = os.environ.get('VOICE', '6af8a8e604ba467b9af5c23f83b9cbdc')   # NANDEZ ESPAÑOL (la más parecida a la referencia de dic 2026); antes: a335d470… Esqueleto voz
segs = json.load(open('narracion.json'))
for i, t in enumerate(segs):
    body = json.dumps({"text": t, "reference_id": VOICE, "format": "wav", "normalize": True, "latency": "normal", "prosody": {"speed": float(__import__("os").environ.get("SPEED", "1.12")), "volume": 0}})
    r = subprocess.run(['curl', '-s', '-m', '180', '-o', f'fish/seg_{i}.wav', '-w', '%{http_code}', '-X', 'POST', 'https://api.fish.audio/v1/tts',
                        '-H', 'Content-Type: application/json', '-H', 'model: s2.1-pro-free', '-d', body], capture_output=True, text=True)
    print(i, r.stdout, flush=True)
    if r.stdout != '200': print(open(f'fish/seg_{i}.wav', 'rb').read()[:300]); sys.exit(1)
