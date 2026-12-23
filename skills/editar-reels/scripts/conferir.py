"""Confere um Reel antes de entregar: dados técnicos + folha com 12 quadros.

Uso:  python conferir.py final.mp4
A folha (<nome>-conferencia.png) mostra em vermelho as áreas que o Instagram cobre com botões e legenda.
Os números são uma referência conservadora: o app muda. Conferir a folha não substitui assistir com som.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit(__doc__)
v = Path(sys.argv[1])


def rodar(*c):
    r = subprocess.run(list(map(str, c)), capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(r.stderr[-1000:])
    return r


d = json.loads(rodar("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v).stdout)
vid = next(s for s in d["streams"] if s["codec_type"] == "video")
aud = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
dur = float(d["format"]["duration"])
log = rodar("ffmpeg", "-hide_banner", "-i", v, "-vf", "blackdetect=d=0.1:pix_th=0.05",
            *(["-af", "ebur128"] if aud else []), "-f", "null", "-").stderr
vol = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
itens = [
    ("Tamanho 1080x1920", (vid["width"], vid["height"]) == (1080, 1920), f"{vid['width']}x{vid['height']}"),
    ("Vídeo H.264", vid["codec_name"] == "h264", vid["codec_name"]),
    ("Tem áudio", aud is not None, aud["codec_name"] if aud else "sem faixa"),
    ("Volume entre -17 e -11 LUFS", bool(vol) and -17 <= float(vol[-1]) <= -11, vol[-1] if vol else "?"),
    ("Sem tela preta", "black_start" not in log, " ".join(re.findall(r"black_start:[\d.]+", log)) or "ok"),
]
for nome, ok, valor in itens:
    print(("OK      " if ok else "ATENÇÃO ") + f"{nome}: {valor}")
print(f"Duração: {dur:.1f}s")
folha = v.with_name(v.stem + "-conferencia.png")
zona = "drawbox=0:0:1080:220:red@0.25:fill,drawbox=0:1560:1080:360:red@0.25:fill,drawbox=950:900:130:660:red@0.25:fill"
rodar("ffmpeg", "-v", "error", "-y", "-i", v, "-vf",
      f"scale=1080:1920,{zona},fps={12 / dur:.6f}:round=up:start_time=0,scale=300:-1,tile=6x2:padding=8:margin=8",
      "-frames:v", 1, folha)
print("Folha:", folha)
sys.exit(0 if all(ok for _, ok, _ in itens) else 1)
