"""Transforma um JSON em artes prontas de carrossel (1080x1350) ou stories (1080x1920).

Uso:  python gerar.py exemplo/post.json      -> PNGs em exemplo/artes/

Instalar uma vez:  pip install playwright && playwright install chromium

{
  "formato": "carrossel",                       // ou "stories"
  "marca": {"cor": "#0B3D26", "texto": "#FFFFFF", "fonte": "Figtree", "logo": "logo.png"},
  "laminas": [
    {"foto": "1.jpg", "logo": true, "titulo": "Pergunta ou promessa", "texto": "Uma frase de apoio"},
    {"foto": "2.jpg", "etiqueta": "Antes", "titulo": "Uma ideia só", "texto": "Explicação curta"},
    {"titulo": "Salva pra depois", "lista": ["Primeiro", "Segundo", "Terceiro"]}
  ]
}
Sem "foto", a lâmina usa a cor da marca. "titulo_px" muda o tamanho de um título.
Avisa e termina com erro se algum texto passar da área segura.
"""
import html
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

if len(sys.argv) != 2:
    raise SystemExit(__doc__)
arq = pathlib.Path(sys.argv[1]).resolve()
P, base = json.loads(arq.read_text(encoding="utf-8")), arq.parent
M = {"cor": "#14213D", "texto": "#FFFFFF", "fonte": "Figtree", **P.get("marca", {})}
stories = P.get("formato", "carrossel") == "stories"
ALT, TOPO, FUNDO = (1920, 270, 380) if stories else (1350, 84, 84)
CSS = f"""@import url('https://fonts.googleapis.com/css2?family={M['fonte'].replace(' ', '+')}:wght@500;600;700;800&display=block');
*{{box-sizing:border-box;margin:0}}body{{font-family:'{M['fonte']}',Arial,sans-serif;color:{M['texto']}}}
.c{{position:relative;width:1080px;height:{ALT}px;overflow:hidden;background:{M['cor']} center/cover}}
.c.foto:before{{content:'';position:absolute;inset:0;background:linear-gradient({M['cor']}E6,{M['cor']}99 38%,{M['cor']}00 64%)}}
.t{{position:absolute;left:84px;right:84px;top:{TOPO}px;text-align:center}}
.c:not(.foto) .t{{top:{(TOPO + ALT - FUNDO) // 2}px;transform:translateY(-50%)}}
img{{max-width:220px;max-height:160px;display:block;margin:0 auto 36px}}
.e{{font-weight:700;font-size:36px;margin-bottom:22px}}
h1{{font-weight:800;letter-spacing:-.03em;line-height:1;text-wrap:balance}}
p{{font-weight:600;font-size:42px;line-height:1.3;margin-top:28px;text-wrap:balance}}
ul{{padding:0;margin-top:56px;text-align:left}}
li{{list-style:none;display:flex;gap:26px;font-weight:600;font-size:44px;line-height:1.2;margin-top:40px}}
li:before{{content:'';flex:none;width:44px;height:44px;border:5px solid;border-radius:9px;margin-top:3px}}
.s{{position:absolute;right:64px;bottom:56px;width:84px}}"""
SETA = ('<svg class="s" viewBox="0 0 84 40" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" '
        'stroke-linejoin="round"><path d="M4 20H78M62 5l16 15-16 15"/></svg>')
esc = lambda s: html.escape(s).replace("\n", "<br>")


def uri(nome):
    f = (base / nome).resolve()
    if not f.exists():
        raise SystemExit(f"Não achei a imagem: {f}")
    return f.as_uri()


def lamina(x, ultima):
    foto = f' foto" style="background-image:url(\'{uri(x["foto"])}\')' if x.get("foto") else ""
    m = f'<img src="{uri(M["logo"])}">' if x.get("logo") and M.get("logo") else ""
    m += f'<div class="e">{esc(x["etiqueta"])}</div>' if x.get("etiqueta") else ""
    m += f'<h1 style="font-size:{x.get("titulo_px", 108)}px">{esc(x["titulo"])}</h1>'
    m += f'<p>{esc(x["texto"])}</p>' if x.get("texto") else ""
    m += "<ul>" + "".join(f"<li><span>{esc(i)}</span></li>" for i in x["lista"]) + "</ul>" if x.get("lista") else ""
    return f'<div class="c{foto}"><div class="t">{m}</div>{"" if stories or ultima else SETA}</div>'


saida, erro = base / "artes", False
saida.mkdir(exist_ok=True)
tmp = base / "_lamina.html"
with sync_playwright() as p:
    nav = p.chromium.launch()
    pg = nav.new_page(viewport={"width": 1080, "height": ALT})
    try:
        for i, x in enumerate(P["laminas"], 1):
            tmp.write_text(f'<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>{CSS}</style>'
                           + lamina(x, i == len(P["laminas"])), encoding="utf-8")
            pg.goto(tmp.as_uri(), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            topo, fundo, largo = pg.evaluate("""() => {const t=document.querySelector('.t'), r=t.getBoundingClientRect();
                return [Math.round(r.top), Math.round(r.bottom), t.scrollWidth>t.clientWidth]}""")
            ruim = topo < TOPO or fundo > ALT - FUNDO or largo
            erro |= ruim
            pg.screenshot(path=str(saida / f"{i:02d}.png"))
            print(f"{i:02d}.png", "ATENÇÃO: texto fora da área segura, encurte" if ruim else "ok")
    finally:
        nav.close()
        tmp.unlink(missing_ok=True)
print("Pasta:", saida)
sys.exit(1 if erro else 0)
