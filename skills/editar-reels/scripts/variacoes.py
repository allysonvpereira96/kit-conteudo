"""Gera o mesmo vídeo com vários ganchos na tela, para testar qual prende mais.

Uso:
  python variacoes.py cena.mp4 --gancho "Primeira frase" --gancho "Segunda frase"
  opções: --de 1.5 --ate 12 --centro 0.5 --y 700 --tamanho 64
Saída: cena-A.mp4, cena-B.mp4... ao lado do original. A música entra depois, no app do Instagram.
"""
import argparse
from pathlib import Path

from editar import montar

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("video", type=Path)
ap.add_argument("--gancho", action="append", required=True)
ap.add_argument("--de", type=float, default=0)
ap.add_argument("--ate", type=float)
ap.add_argument("--centro", type=float, default=0.5)
ap.add_argument("--y", type=int, default=700)
ap.add_argument("--tamanho", type=int, default=64)
a = ap.parse_args()
for i, g in enumerate(a.gancho):
    montar({"saida": f"{a.video.stem}-{chr(65 + i)}.mp4", "legenda": False,
            "trechos": [{"arquivo": a.video.name, "de": a.de, "ate": a.ate, "centro": a.centro}],
            "titulo": {"texto": g, "y": a.y, "tamanho": a.tamanho}}, a.video.parent)
