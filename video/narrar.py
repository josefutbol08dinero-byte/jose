"""Genera la narración (voz masculina es-MX, offline) por escena y los tiempos de cada palabra."""
import json, wave, io, numpy as np
from piper import PiperVoice, SynthesisConfig

GUION = [
 "En mil novecientos treinta y dos, Australia perdió una guerra contra unos pájaros.",
 "Veinte mil emús invadieron los campos de trigo, y los granjeros, desesperados, pidieron ayuda al ejército.",
 "El gobierno envió a tres soldados con dos ametralladoras. Parecía un plan perfecto.",
 "Pero los emús se dividían en grupos pequeños, y las balas apenas les hacían cosquillas.",
 "Cada vez que los soldados se acercaban, los pájaros salían corriendo, más rápido que el camión.",
 "Tras semanas de persecución, el ejército se retiró, derrotado.",
 "Los periódicos se burlaron: los emús habían ganado. Y cuando volvieron a intentarlo, perdieron otra vez.",
 "Moraleja: nunca subestimes a un pájaro que corre cincuenta kilómetros por hora.",
]
v = PiperVoice.load("build/voice/es_MX-claude-high.onnx", config_path="build/voice/es_MX-claude-high.onnx.json")
cfg = SynthesisConfig(length_scale=1.1, noise_scale=0.55, noise_w_scale=0.7)
SR = v.config.sample_rate
clips = []
for i, t in enumerate(GUION):
    chunks = [np.frombuffer(c.audio_int16_bytes, dtype=np.int16) for c in v.synthesize(t, syn_config=cfg)]
    clips.append(np.concatenate(chunks).astype(np.float32) / 32768)
GAP = 0.45
total = sum(len(c) / SR + GAP for c in clips)
print("total narración", round(total, 2))
json.dump({"sr": SR, "gap": GAP, "text": GUION, "dur": [len(c) / SR for c in clips]}, open("build/narr_meta.json", "w"))
np.save("build/narr_clips.npy", np.array(clips, dtype=object), allow_pickle=True)
