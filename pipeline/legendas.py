"""Legendas grandes, palavra por palavra, com a palavra falada em destaque.

Ficam na faixa segura das 3 plataformas: longe do rodapé (descrição/botões)
e da lateral direita (curtir/comentar) do TikTok, Reels e Shorts.
"""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from voz import Palavra

RAIZ = Path(__file__).resolve().parent.parent
FONTE = RAIZ / "assets" / "fonts" / "Anton-Regular.ttf"
W, H = 1080, 1920
Y_CENTRO = int(H * 0.63)
LARGURA_MAX = 880
COR = (255, 255, 255)
DESTAQUE = (255, 196, 70)


def agrupar(palavras: list[Palavra], max_palavras=3, max_chars=18) -> list[list[Palavra]]:
    """Quebra em blocos curtos, respeitando a pontuação."""
    blocos, atual = [], []
    for p in palavras:
        atual.append(p)
        chars = sum(len(x.texto) + 1 for x in atual)
        if re.search(r"[.!?…,:;]$", p.texto) or len(atual) >= max_palavras or chars >= max_chars:
            blocos.append(atual)
            atual = []
    if atual:
        blocos.append(atual)
    return blocos


@lru_cache(maxsize=8)
def fonte(tam):
    return ImageFont.truetype(str(FONTE), tam)


def _limpar(t):
    return t.upper().strip()


@lru_cache(maxsize=256)
def render_bloco(textos: tuple[str, ...], ativo: int, tam: int = 118) -> Image.Image:
    f = fonte(tam)
    esp = int(tam * 0.28)
    larguras = [f.getlength(_limpar(t)) for t in textos]
    # quebra em até 2 linhas se não couber
    linhas, linha, larg = [], [], 0
    for i, lw in enumerate(larguras):
        if linha and larg + esp + lw > LARGURA_MAX:
            linhas.append(linha)
            linha, larg = [], 0
        linha.append(i)
        larg += (esp if larg else 0) + lw
    linhas.append(linha)
    if max(sum(larguras[i] for i in l) + esp * (len(l) - 1) for l in linhas) > LARGURA_MAX and tam > 70:
        return render_bloco(textos, ativo, tam - 12)
    alt_linha = int(tam * 1.18)
    img = Image.new("RGBA", (W, alt_linha * len(linhas) + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for li, l in enumerate(linhas):
        total = sum(larguras[i] for i in l) + esp * (len(l) - 1)
        x = (W - total) / 2
        y = 20 + li * alt_linha
        for i in l:
            cor = DESTAQUE if i == ativo else COR
            d.text((x, y), _limpar(textos[i]), font=f, fill=cor, stroke_width=9, stroke_fill=(0, 0, 0))
            x += larguras[i] + esp
    return img


class Legendas:
    def __init__(self, palavras: list[Palavra]):
        self.blocos = agrupar(palavras)

    def desenhar(self, quadro: Image.Image, t: float):
        bloco = None
        for i, b in enumerate(self.blocos):
            proximo = self.blocos[i + 1][0].inicio if i + 1 < len(self.blocos) else b[-1].fim + 1.0
            if b[0].inicio - 0.05 <= t < proximo:
                bloco = b
                break
        if bloco is None:
            return quadro
        ativo = next((i for i, p in enumerate(bloco) if p.inicio <= t < p.fim), len(bloco) - 1)
        img = render_bloco(tuple(p.texto for p in bloco), ativo)
        # "pop" na entrada do bloco
        idade = t - bloco[0].inicio
        esc = 0.82 + 0.18 * min(1.0, max(0.0, idade / 0.12))
        if esc < 0.999:
            img = img.resize((int(img.width * esc), int(img.height * esc)), Image.BILINEAR)
        quadro.paste(img, ((W - img.width) // 2, Y_CENTRO - img.height // 2), img)
        return quadro


def selo(quadro: Image.Image, texto: str):
    """Assinatura discreta do canal no topo (identidade fixa)."""
    if not texto:
        return quadro
    f = fonte(44)
    t = texto.upper()
    largura = f.getlength(t)
    d = ImageDraw.Draw(quadro)
    d.text(((W - largura) / 2, int(H * 0.115)), t, font=f, fill=(255, 196, 70), stroke_width=4, stroke_fill=(0, 0, 0))
    return quadro
