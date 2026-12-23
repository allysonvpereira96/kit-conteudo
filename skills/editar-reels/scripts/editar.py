"""Monta um Reel 1080x1920 a partir de um plano de cortes em JSON.

Uso:  python editar.py plano.json

plano.json (caminhos relativos à pasta do próprio plano):
{
  "saida": "final.mp4",
  "trechos": [                                   // a fala, na ordem final
    {"arquivo": "take1.mp4", "de": 0.70, "ate": 6.40},
    {"arquivo": "take1.mp4", "de": 7.10, "ate": 12.0, "zoom": 1.08},
    {"arquivo": "take2.mp4", "de": 2.45, "ate": 9.0, "centro": 0.35}
  ],
  "apoio": [                                     // imagens por cima da fala (opcional)
    {"arquivo": "detalhe.mp4", "inicio": 0.8, "em": 3.0, "ate": 5.5}
  ],
  "titulo":  {"texto": "Como a gente faz", "ate": 3.5, "y": 260, "tamanho": 92},
  "legenda": {"destaque": "#FFC233", "y": 1400, "tamanho": 84, "maiusculas": false},
  "correcoes": {"bite": "Byte", "contesto": "contexto"}
}
centro: posição horizontal do rosto na gravação deitada (0 = esquerda, 1 = direita).
zoom:   1.08 num trecho disfarça a emenda com o anterior.
em/ate do apoio: tempo no vídeo FINAL. inicio: ponto do arquivo de apoio.
A legenda usa o <arquivo>.palavras.json gerado pelo transcrever.py; sem ele, sai sem legenda.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

L, A, FPS = 1080, 1920, 30
FONTES = Path(__file__).resolve().parent / "fontes"
# iPhone grava em HDR: sem esta conversão o vídeo sai lavado ou estourado
HDR = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
       "zscale=t=bt709:m=bt709:r=tv,")
FRACAS = set("a o e é as os que de da do das dos com pra para um uma por em no na se seu sua meu".split())


def rodar(cmd, **k):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", **k)
    if r.returncode:
        raise SystemExit("ffmpeg falhou:\n" + r.stderr[-1500:])
    return r.stdout


def info(arq):
    if not Path(arq).exists():
        raise SystemExit(f"Não achei o arquivo: {arq}")
    d = json.loads(rodar(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", arq]))
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    if v is None:
        raise SystemExit(f"Arquivo sem imagem: {arq}")
    return dict(hdr=v.get("color_transfer") in ("arib-std-b67", "smpte2084"),
                audio=any(s["codec_type"] == "audio" for s in d["streams"]),
                dur=float(d["format"]["duration"]))


def quadro(t):
    return round(t * FPS)


def filtro(hdr, centro=0.5, zoom=1.0):
    l, a = round(L * zoom / 2) * 2, round(A * zoom / 2) * 2
    return (f"scale={l}:{a}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={L}:{A}:(iw-{L})*{centro}:(ih-{A})/2,{HDR if hdr else ''}"
            f"setsar=1,fps={FPS},format=yuv420p,setpts=PTS-STARTPTS")


def tempo(t):
    c = max(0, round(t * 100))
    return f"{c // 360000}:{c // 6000 % 60:02d}:{c // 100 % 60:02d}.{c % 100:02d}"


def cor(h):
    h = h.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}&".upper()


def corrigir(p, correcoes):
    nucleo = p.strip(".,!?;:")
    novo = correcoes.get(nucleo.lower())
    return p if novo is None else (p.replace(nucleo, novo) if novo else "")


def blocos(palavras):
    """Até 3 palavras por vez, quebrando na pontuação e sem terminar em palavra fraca."""
    grupos, atual = [], []
    for i, w in enumerate(palavras):
        atual.append(w)
        t = " ".join(x[2] for x in atual)
        fraca = w[2].strip(".,!?;:").lower() in FRACAS
        pausa = i + 1 < len(palavras) and palavras[i + 1][0] - w[1] > 0.5
        if w[2][-1] in ".,!?;:" or pausa or len(t) >= 20 or ((len(atual) >= 3 or len(t) >= 14) and not fraca):
            grupos.append(atual)
            atual = []
    return grupos + ([atual] if atual else [])


def montar_ass(palavras, titulo, leg, total):
    lt, ly = leg.get("tamanho", 84), leg.get("y", 1400)
    tt, ty = (titulo or {}).get("tamanho", 92), (titulo or {}).get("y", 260)
    # o libass mede a altura da linha; na Montserrat isso é 1,22x o tamanho da letra
    lt, tt = round(lt * 1.22), round(tt * 1.22)
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {L}
PlayResY: {A}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Leg,Montserrat,{lt},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,5,2,5,120,140,0,1
Style: Tit,Montserrat,{tt},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,8,110,140,{ty},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    limpa = lambda s: s.replace("{", "(").replace("}", ")").replace("\n", "\\N")
    if titulo:
        fim = min(titulo.get("ate") or total, total)
        ass += f"Dialogue: 1,{tempo(0)},{tempo(fim)},Tit,,0,0,0,,{limpa(titulo['texto'])}\n"
    d, br = "{\\c" + cor(leg.get("destaque", "#FFC233")) + "}", "{\\c&H00FFFFFF&}"
    caixa = str.upper if leg.get("maiusculas") else str
    gs = blocos(palavras)
    for i, g in enumerate(gs):
        limite = gs[i + 1][0][0] if i + 1 < len(gs) else total
        fim = min(limite, g[-1][1] + 0.5, total)
        for k, w in enumerate(g):
            t0, t1 = w[0], g[k + 1][0] if k + 1 < len(g) else fim
            if t1 <= t0:
                continue
            txt = " ".join((d + x + br) if j == k else x
                           for j, x in enumerate(caixa(limpa(p[2])).rstrip(".,;:") for p in g))
            ass += f"Dialogue: 0,{tempo(t0)},{tempo(t1)},Leg,,0,0,0,,{{\\pos({L // 2},{ly})}}{txt}\n"
    return ass


def montar(plano, base):
    base = Path(base)
    if not plano.get("trechos"):
        raise SystemExit("O plano precisa de pelo menos um trecho.")
    saida = base / plano.get("saida", "final.mp4")
    cache, trechos, t = {}, [], 0
    ler = lambda nome: cache.setdefault(nome, info(base / nome))
    for x in plano["trechos"]:
        i = ler(x["arquivo"])
        de, ate = x.get("de", 0), min(x.get("ate") or i["dur"], i["dur"])
        n = quadro(ate - de)
        if n < 1:
            raise SystemExit(f"Trecho vazio: {x}")
        trechos.append(dict(x, de=de, n=n, q=t, **i))
        t += n
    total_q, total = t, t / FPS
    if saida.resolve() in {(base / n).resolve() for n in cache}:
        raise SystemExit("A saída tem o mesmo nome de um vídeo original. Mude o campo 'saida'.")

    # imagem: a fala, com o apoio cobrindo os intervalos pedidos
    apoio = sorted(plano.get("apoio", []), key=lambda b: b["em"])
    for a, b in zip(apoio, apoio[1:]):
        if b["em"] < a["ate"]:
            raise SystemExit(f"Dois apoios se sobrepõem em {b['em']}s.")
    cenas = []
    for x in trechos:
        p, fim = x["q"], x["q"] + x["n"]
        for b in apoio:
            b0, b1 = max(quadro(b["em"]), x["q"]), min(quadro(b["ate"]), fim)
            if b1 <= b0:
                continue
            if b0 > p:
                cenas.append((x, x["de"] + (p - x["q"]) / FPS, b0 - p))
            cenas.append((dict(b, **ler(b["arquivo"])),
                          b.get("inicio", 0) + (b0 - quadro(b["em"])) / FPS, b1 - b0))
            p = b1
        if p < fim:
            cenas.append((x, x["de"] + (p - x["q"]) / FPS, fim - p))

    palavras, corr = [], {k.lower(): v for k, v in plano.get("correcoes", {}).items()}
    for x in trechos:
        arq = (base / x["arquivo"])
        arq = arq.with_name(arq.stem + ".palavras.json")
        if plano.get("legenda") is False or not arq.exists():
            continue
        for a, b, p in json.loads(arq.read_text(encoding="utf-8")):
            meio, p = (a + b) / 2, corrigir(p, corr)
            if p and x["de"] <= meio < x["de"] + x["n"] / FPS:
                o = x["q"] / FPS - x["de"]
                palavras.append([max(a, x["de"]) + o, min(b + o, (x["q"] + x["n"]) / FPS), p])

    with tempfile.TemporaryDirectory(prefix="reel-") as tmp:
        tmp = Path(tmp)
        (tmp / "fontes").mkdir()
        for f in FONTES.glob("*.ttf"):
            shutil.copy(f, tmp / "fontes")
        for k, (x, ss, n) in enumerate(cenas):
            rodar(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", (base / x["arquivo"]).resolve(),
                   "-vf", filtro(x["hdr"], x.get("centro", 0.5), x.get("zoom", 1.0)) + ",tpad=stop=-1:stop_mode=clone",
                   "-frames:v", n, "-an", "-c:v", "libx264", "-preset", "fast", "-crf", 16, tmp / f"{k:03d}.mp4"])
        (tmp / "lista.txt").write_text("".join(f"file '{k:03d}.mp4'\n" for k in range(len(cenas))))
        ent, fs = [], []
        for k, x in enumerate(trechos):
            d = x["n"] / FPS
            if x["audio"]:
                ent += ["-ss", f"{x['de']:.3f}", "-t", f"{d:.4f}", "-i", (base / x["arquivo"]).resolve()]
            else:
                ent += ["-f", "lavfi", "-t", f"{d:.4f}", "-i", "anullsrc=r=48000:cl=stereo"]
            fs.append(f"[{k}:a:0]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,apad,"
                      f"atrim=0:{d:.4f},afade=t=in:d=0.02,afade=t=out:st={max(0, d - .03):.4f}:d=0.03[a{k}]")
        vol = "loudnorm=I=-14:TP=-1.5:LRA=11," if any(x["audio"] for x in trechos) else ""
        rodar(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex",
               ";".join(fs) + ";" + "".join(f"[a{k}]" for k in range(len(trechos)))
               + f"concat=n={len(trechos)}:v=0:a=1,{vol}aresample=48000[s]", "-map", "[s]", tmp / "voz.wav"])
        (tmp / "texto.ass").write_text(
            montar_ass(palavras, plano.get("titulo"), plano.get("legenda") or {}, total), encoding="utf-8")
        rodar(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "lista.txt", "-i", "voz.wav",
               "-vf", "ass=texto.ass:fontsdir=fontes", "-map", "0:v", "-map", "1:a", "-frames:v", total_q,
               "-t", f"{total:.4f}", "-c:v", "libx264", "-preset", "medium", "-crf", 18, "-pix_fmt", "yuv420p",
               "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "final.mp4"], cwd=tmp)
        saida.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(tmp / "final.mp4", saida)
    print(f"OK {saida}  {total:.1f}s  {len(cenas)} cenas  {len(palavras)} palavras na legenda")
    return saida


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    p = Path(sys.argv[1])
    montar(json.loads(p.read_text(encoding="utf-8")), p.parent)
