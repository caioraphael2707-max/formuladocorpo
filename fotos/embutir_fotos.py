#!/usr/bin/env python3
"""Otimiza as fotos de ./fotos e embute no HTML da prévia.

Nomes esperados (jpg, jpeg, png ou webp):
  retrato      foto de quem atende (cortada em 4:5)
  fachada      fachada da unidade (cortada em 3:2)
  consultorio  consultório (cortado em 3:2)

Uso, na pasta do projeto:  python3 fotos/embutir_fotos.py
Pode rodar de novo quantas vezes quiser: a foto anterior é substituída.
Os metadados (EXIF, inclusive GPS) são descartados.
"""
import base64, html, io, re, sys
from pathlib import Path
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
HTML = RAIZ / "Face Clinic RJ site previa.html"
PASTA = RAIZ / "fotos"
ESPACOS = {
    #  nome        (largura, altura, foco vertical)
    "retrato":     (720, 900, 0.35),
    "fachada":     (1080, 720, 0.5),
    "consultorio": (1080, 720, 0.5),
}
EXTS = (".jpg", ".jpeg", ".png", ".webp")


def achar(nome):
    for f in sorted(PASTA.iterdir()):
        if f.stem.lower() == nome and f.suffix.lower() in EXTS:
            return f
        if f.stem.lower() == nome and f.suffix.lower() in (".heic", ".heif"):
            sys.exit(f"{f.name}: HEIC não é suportado. Exporte como JPG e rode de novo.")
    return None


def otimizar(arquivo, larg, alt, foco):
    img = Image.open(arquivo)
    img = ImageOps.exif_transpose(img).convert("RGB")
    img = ImageOps.fit(img, (larg, alt), Image.LANCZOS, centering=(0.5, foco))
    for q in (74, 66, 58, 50):
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= 160_000:
            break
    return buf.getvalue()


def main():
    doc = HTML.read_text(encoding="utf-8")
    feitos = 0
    for nome, (larg, alt, foco) in ESPACOS.items():
        f = achar(nome)
        if not f:
            print(f"{nome}: sem foto, o espaço continua com o desenho.")
            continue
        m = re.search(r'data-foto="%s" data-alt="([^"]*)"' % nome, doc)
        texto_alt = html.unescape(m.group(1)) if m else ""
        dados = otimizar(f, larg, alt, foco)
        tag = ('<img src="data:image/webp;base64,%s" alt="%s" width="%d" height="%d" '
               'decoding="async" loading="lazy">') % (
            base64.b64encode(dados).decode(), html.escape(texto_alt, quote=True), larg, alt)
        padrao = re.compile(r"(<!--FOTO:%s-->).*?(<!--/FOTO:%s-->)" % (nome, nome), re.S)
        if not padrao.search(doc):
            print(f"{nome}: marcador não encontrado no HTML.")
            continue
        doc = padrao.sub(lambda mm: mm.group(1) + tag + mm.group(2), doc)
        feitos += 1
        print(f"{nome}: {f.name} -> {larg}x{alt} WebP, {len(dados)//1024} KB")
    HTML.write_text(doc, encoding="utf-8")
    print(f"{feitos} foto(s) embutida(s). HTML: {HTML.stat().st_size//1024} KB")


if __name__ == "__main__":
    main()
