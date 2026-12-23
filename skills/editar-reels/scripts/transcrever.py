"""Transcreve vídeos no próprio computador (grátis, sem enviar nada para a internet).

Uso:
  python transcrever.py video1.mp4 video2.mov
  python transcrever.py video.mp4 --modelo medium      # mais preciso, mais lento
  python transcrever.py video.mp4 --video-use          # gera também o JSON que a skill video-use lê

Para cada vídeo gera, ao lado dele:
  <nome>.palavras.json   [[início, fim, "palavra"], ...]  usado pelo editar.py
  <nome>.transcricao.txt frases com tempo, para escolher os cortes
Na primeira vez o modelo é baixado (o small tem cerca de 500 MB).
"""
import argparse
import json
from pathlib import Path


def para_video_use(palavras):
    """Mesmo formato do transcritor pago que a video-use usa por padrão."""
    itens, fim = [], None
    for a, b, p in palavras:
        if fim is not None and a - fim > 0.05:
            itens.append(dict(type="spacing", text=" ", start=fim, end=a, speaker_id="speaker_0"))
        itens.append(dict(type="word", text=p, start=a, end=b, speaker_id="speaker_0"))
        fim = b
    return dict(language_code="pt", language_probability=1.0,
                text=" ".join(p for *_, p in palavras), words=itens)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("videos", nargs="+", type=Path)
    ap.add_argument("--modelo", default="small", help="tiny, base, small, medium, large-v3")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--video-use", action="store_true")
    a = ap.parse_args()

    from faster_whisper import WhisperModel
    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    for v in a.videos:
        if not v.exists():
            raise SystemExit(f"Não achei o arquivo: {v}")
        segmentos, _ = modelo.transcribe(str(v), language=a.idioma, beam_size=5,
                                         vad_filter=True, word_timestamps=True)
        palavras, linhas = [], []
        for s in segmentos:
            linhas.append(f"[{s.start:7.2f} - {s.end:7.2f}] {s.text.strip()}")
            palavras += [[round(w.start, 3), round(w.end, 3), w.word.strip()]
                         for w in s.words or [] if w.word.strip()]
        v.with_name(v.stem + ".palavras.json").write_text(
            json.dumps(palavras, ensure_ascii=False), encoding="utf-8")
        v.with_name(v.stem + ".transcricao.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
        if a.video_use:
            d = v.parent / "edit" / "transcripts"
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{v.stem}.json").write_text(
                json.dumps(para_video_use(palavras), ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{v.name}: {len(palavras)} palavras")


if __name__ == "__main__":
    main()
