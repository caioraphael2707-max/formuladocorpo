"""Cenas visuais do vídeo.

Duas fontes de imagem:
1. `imagem`: um arquivo (PNG/JPG) gerado por IA ou banco de imagens. O pipeline aplica
   movimento de câmera (Ken Burns), luz e granulação. É o caminho recomendado em produção.
2. Cenas procedurais (desenhadas por código): silhuetas animadas, sem custo, sem API.
   Servem para testes e como estética "silhueta noturna" própria do canal.

Toda cena expõe `quadro(t)` e devolve um PIL.Image RGB 1080x1920.
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
BW, BH = 1296, 2304  # tela maior que o quadro, para a câmera poder se mover

AMBAR = np.array([255, 178, 82], np.float32)
VERMELHO = np.array([255, 70, 50], np.float32)
AZUL_LUA = np.array([170, 200, 255], np.float32)


# ----------------------------------------------------------------- utilidades
def grad_v(h, w, paradas):
    ys = np.linspace(0, 1, h)
    col = np.zeros((h, 3), np.float32)
    pos = [p for p, _ in paradas]
    for c in range(3):
        col[:, c] = np.interp(ys, pos, [cor[c] for _, cor in paradas])
    return np.repeat(col[:, None, :], w, axis=1)


def mascara(w, h, desenhar, ss=2):
    """Desenha em 2x e reduz: bordas suaves (antialias)."""
    im = Image.new("L", (w * ss, h * ss), 0)
    desenhar(ImageDraw.Draw(im), ss)
    return np.asarray(im.resize((w, h), Image.BOX), np.float32) / 255.0


def pintar(img, m, cor, alpha=1.0):
    a = (m * alpha)[..., None]
    img *= 1 - a
    img += np.asarray(cor, np.float32) * a


def gauss(w, h, cx, cy, r):
    yy, xx = np.ogrid[:h, :w]
    return np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r))).astype(np.float32)


def textura(w, h, rng, escala=10, blur=2.0):
    pequeno = (rng.random((max(h // escala, 2), max(w // escala, 2))) * 255).astype(np.uint8)
    im = Image.fromarray(pequeno).filter(ImageFilter.GaussianBlur(blur)).resize((w, h), Image.BICUBIC)
    a = np.asarray(im, np.float32) / 255.0
    return (a - a.min()) / (a.max() - a.min() + 1e-9)


def suave(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def estrelas(img, rng, n, y_max, ss=2):
    h, w = img.shape[:2]
    pts = [(rng.uniform(0, w), rng.uniform(0, y_max), rng.uniform(0.6, 2.4), rng.uniform(0.3, 1)) for _ in range(n)]
    for brilho in (0.35, 0.7, 1.0):
        sel = [p for p in pts if abs(p[3] - brilho) < 0.2]
        m = mascara(w, h, lambda d, k: [d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=255) for x, y, r, _ in sel], ss)
        img += m[..., None] * np.array([230, 235, 255], np.float32) * brilho


def brilhos_agua(w, h, rng, y0, y1, n, foco_x=None, largura_foco=120):
    """Reflexos horizontais na água. Mais densos sob a lua/luz (foco_x)."""
    def desenhar(d, k):
        for _ in range(n):
            y = rng.uniform(y0, y1)
            prof = (y - y0) / (y1 - y0 + 1e-9)
            if foco_x is not None and rng.random() < 0.6:
                x = rng.normal(foco_x, largura_foco * (0.5 + prof))
            else:
                x = rng.uniform(0, w)
            comp = rng.uniform(8, 40) * (0.4 + 1.6 * prof)
            esp = max(1.0, 3 * prof)
            d.rectangle([(x - comp) * k, y * k, (x + comp) * k, (y + esp) * k], fill=int(rng.uniform(80, 255)))
    return mascara(w, h, desenhar)


# ----------------------------------------------------------------- base
class Cena:
    animada = False

    def __init__(self, p: dict, dur: float, seed: int = 0):
        self.p = p
        self.dur = max(dur, 0.1)
        self.rng = np.random.default_rng(seed)
        self.canvas = self.montar()
        self._estatica = None

    def montar(self) -> np.ndarray:
        raise NotImplementedError

    def luzes(self, img, t, u):
        pass

    def camera(self, u):
        """(escala, centro_x, centro_y, rotação_graus). escala 1 = quadro 1:1 com a tela."""
        h, w = self.canvas.shape[:2]
        fx, fy = self.p.get("foco", (0.5, 0.5))
        mov = self.p.get("camera", "aproxima")
        e = suave(u)
        if mov == "aproxima":
            s = 1.0 + 0.14 * e
        elif mov == "afasta":
            s = 1.14 - 0.14 * e
        else:
            s = 1.06
        cx, cy = w * fx, h * fy
        if mov == "sobe":
            cy = h * (0.62 - 0.24 * e)
        elif mov == "desce":
            cy = h * (0.38 + 0.24 * e)
        elif mov == "lateral":
            cx = w * (0.42 + 0.16 * e)
        return s, cx, cy, 0.0

    def quadro(self, t: float) -> Image.Image:
        u = t / self.dur
        if self.animada:
            img = self.canvas.copy()
            self.luzes(img, t, u)
            fonte = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        else:
            if self._estatica is None:
                self._estatica = Image.fromarray(np.clip(self.canvas, 0, 255).astype(np.uint8))
            fonte = self._estatica
        s, cx, cy, rot = self.camera(u)
        # tremor de câmera na mão, bem sutil
        cx += 3 * math.sin(t * 1.7) + 2 * math.sin(t * 3.1)
        cy += 3 * math.cos(t * 1.3)
        return transformar(fonte, s, cx, cy, rot)


def transformar(fonte: Image.Image, s, cx, cy, rot_graus):
    w, h = fonte.size
    if rot_graus == 0:  # mantém o recorte dentro da tela
        cx = min(max(cx, W / s / 2), w - W / s / 2)
        cy = min(max(cy, H / s / 2), h - H / s / 2)
    th = math.radians(rot_graus)
    c, sn = math.cos(th) / s, math.sin(th) / s
    a, b, d, e = c, -sn, sn, c
    ox, oy = W / 2, H / 2
    dados = (a, b, cx - a * ox - b * oy, d, e, cy - d * ox - e * oy)
    return fonte.transform((W, H), Image.AFFINE, dados, resample=Image.BILINEAR)


# ----------------------------------------------------------------- imagem externa (IA)
class ImagemExterna(Cena):
    """Usa uma imagem pronta (ex.: gerada por IA). Recorta para 9:16 e aplica Ken Burns."""

    def montar(self):
        im = Image.open(self.p["imagem"]).convert("RGB")
        # cobre a tela BWxBH mantendo proporção
        esc = max(BW / im.width, BH / im.height)
        im = im.resize((math.ceil(im.width * esc), math.ceil(im.height * esc)), Image.LANCZOS)
        x0, y0 = (im.width - BW) // 2, (im.height - BH) // 2
        return np.asarray(im.crop((x0, y0, x0 + BW, y0 + BH)), np.float32)


# ----------------------------------------------------------------- farol
def desenhar_farol(d, k, cx, base, altura, larg):
    lt = larg * 0.62
    topo = base - altura
    d.polygon([((cx - larg / 2) * k, base * k), ((cx - lt / 2) * k, topo * k),
               ((cx + lt / 2) * k, topo * k), ((cx + larg / 2) * k, base * k)], fill=255)
    g = altura * 0.035
    d.rectangle([(cx - lt * 0.8) * k, (topo - g) * k, (cx + lt * 0.8) * k, topo * k], fill=255)
    lh = altura * 0.11
    lanterna_top = topo - g - lh
    # caixilhos da lanterna (o vidro fica no meio)
    for fx in (-0.5, -0.17, 0.17, 0.5):
        x = cx + fx * lt * 0.9
        d.rectangle([(x - larg * 0.025) * k, lanterna_top * k, (x + larg * 0.025) * k, (topo - g) * k], fill=255)
    d.polygon([((cx - lt * 0.6) * k, lanterna_top * k), (cx * k, (lanterna_top - altura * 0.08) * k),
               ((cx + lt * 0.6) * k, lanterna_top * k)], fill=255)
    d.line([cx * k, (lanterna_top - altura * 0.08) * k, cx * k, (lanterna_top - altura * 0.12) * k],
           fill=255, width=int(4 * k))
    return (cx, topo - g - lh / 2), (cx - lt * 0.45, lanterna_top, cx + lt * 0.45, topo - g)


def desenhar_rochas(d, k, rng, cx, base, larg_total, h_total):
    pts = [((cx - larg_total) * k, h_total * k)]
    xs = np.linspace(cx - larg_total, cx + larg_total, 22)
    for i, x in enumerate(xs):
        meio = 1 - abs((x - cx) / larg_total)
        pts.append((x * k, (base + 60 - 120 * meio ** 0.7 + rng.uniform(-25, 25)) * k))
    pts.append(((cx + larg_total) * k, h_total * k))
    d.polygon(pts, fill=255)


class Feixe:
    """Feixe giratório do farol, desenhado em baixa resolução e ampliado (fica macio e rápido)."""

    def __init__(self, lamp, tam, comprimento, cor, periodo=3.4, q=4):
        self.q = q
        self.w, self.h = tam[0] // q, tam[1] // q
        self.lx, self.ly = lamp[0] / q, lamp[1] / q
        self.comp = comprimento / q
        self.cor = cor
        self.periodo = periodo
        yy, xx = np.ogrid[:self.h, :self.w]
        self.queda = np.exp(-np.hypot(xx - self.lx, yy - self.ly) / (self.comp * 0.55)).astype(np.float32)
        self.clarao = gauss(tam[0], tam[1], lamp[0], lamp[1], comprimento * 0.05)
        self.halo = gauss(tam[0], tam[1], lamp[0], lamp[1], comprimento * 0.22)

    def aplicar(self, img, t, intensidade=1.0):
        fase = 2 * math.pi * t / self.periodo
        lado = 1 if math.sin(fase) >= 0 else -1
        alcance = 0.2 + 0.8 * abs(math.sin(fase))
        im = Image.new("L", (self.w, self.h), 0)
        d = ImageDraw.Draw(im)
        L = self.comp * alcance
        ab = 0.09
        inc = 0.035
        p1 = (self.lx + lado * L * math.cos(-inc - ab), self.ly + L * math.sin(inc + ab) * 0.6 - L * 0.06)
        p2 = (self.lx + lado * L * math.cos(-inc + ab), self.ly + L * math.sin(inc - ab) * 0.6 + L * 0.1)
        d.polygon([(self.lx, self.ly - 1.5), p1, p2, (self.lx, self.ly + 1.5)], fill=255)
        im = im.filter(ImageFilter.GaussianBlur(3))
        m = np.asarray(im, np.float32) / 255.0 * self.queda
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize(img.shape[1::-1], Image.BILINEAR),
                       np.float32) / 255.0
        frente = max(0.0, math.cos(fase)) ** 6
        img += m[..., None] * self.cor * (0.55 * intensidade)
        img += self.clarao[..., None] * self.cor * (0.9 + 1.6 * frente) * intensidade
        img += self.halo[..., None] * self.cor * (0.12 + 0.5 * frente) * intensidade


class Farol(Cena):
    animada = True

    def montar(self):
        p, rng = self.p, self.rng
        perto = p.get("perto", False)
        self.aceso = not p.get("apagado", False)
        cor = VERMELHO if p.get("cor") == "vermelho" else AMBAR
        hz = 0.64
        img = grad_v(BH, BW, [(0, (3, 6, 16)), (0.4, (10, 22, 48)), (hz, (34, 56, 92)),
                              (hz + 0.001, (14, 26, 46)), (1, (2, 4, 10))])
        estrelas(img, rng, 260, BH * 0.5)
        lua = (BW * 0.8, BH * 0.16)
        if not perto:
            img += gauss(BW, BH, *lua, 160)[..., None] * AZUL_LUA * 0.25
            img += mascara(BW, BH, lambda d, k: d.ellipse([(lua[0] - 48) * k, (lua[1] - 48) * k,
                                                             (lua[0] + 48) * k, (lua[1] + 48) * k], fill=255))[..., None] * 220
        self.agua = [brilhos_agua(BW, BH, np.random.default_rng(i), BH * hz, BH, 900, foco_x=lua[0]) for i in range(3)]
        if perto:
            cx, base, alt, larg = BW * 0.5, BH * 1.5, BH * 1.1, BW * 0.5
        else:
            cx, base, alt, larg = BW * 0.46, BH * 0.72, BH * 0.44, BW * 0.17
        holder = {}

        def silhueta(d, k):
            holder["lamp"], holder["vidro"] = desenhar_farol(d, k, cx, base, alt, larg)
            if not perto:
                desenhar_rochas(d, k, rng, cx, base, BW * 0.55, BH)
        m = mascara(BW, BH, silhueta)
        pintar(img, m, (5, 7, 12))
        x0, y0, x1, y1 = holder["vidro"]
        vidro = mascara(BW, BH, lambda d, k: d.rectangle([x0 * k, y0 * k, x1 * k, y1 * k], fill=255)) * (1 - m)
        if self.aceso:
            pintar(img, vidro, cor * 0.9)
        else:
            pintar(img, vidro, (16, 22, 32))
        self.lamp = holder["lamp"]
        self.feixe = Feixe(self.lamp, (BW, BH), BW * (1.6 if perto else 1.1), cor)
        self.neblina = textura(BW * 2, BH, rng, escala=40, blur=3) if p.get("neblina") else None
        p.setdefault("foco", (0.5, 0.4) if perto else (0.47, 0.5))
        return img

    def luzes(self, img, t, u):
        fase = (t * 6) % 3
        i = int(fase)
        a = fase - i
        agua = self.agua[i] * (1 - a) + self.agua[(i + 1) % 3] * a
        img += agua[..., None] * np.array([90, 110, 150], np.float32) * 0.6
        if self.aceso:
            self.feixe.aplicar(img, t + self.p.get("fase", 0.0))
        if self.neblina is not None:
            off = int(t * 50) % BW
            f = self.neblina[:, off:off + BW] * 0.55
            pintar(img, f, (60, 70, 88))


# ----------------------------------------------------------------- barco
class Barco(Cena):
    animada = True

    def montar(self):
        p, rng = self.p, self.rng
        hz = 0.56
        img = grad_v(BH, BW, [(0, (3, 6, 16)), (hz, (30, 50, 84)), (hz + 0.001, (12, 22, 40)), (1, (2, 4, 9))])
        estrelas(img, rng, 220, BH * 0.45)
        lua = (BW * 0.26, BH * 0.2)
        img += gauss(BW, BH, *lua, 200)[..., None] * AZUL_LUA * 0.25
        img += mascara(BW, BH, lambda d, k: d.ellipse([(lua[0] - 60) * k, (lua[1] - 60) * k,
                                                         (lua[0] + 60) * k, (lua[1] + 60) * k], fill=255))[..., None] * 225
        self.agua = [brilhos_agua(BW, BH, np.random.default_rng(10 + i), BH * hz, BH, 1300, foco_x=lua[0], largura_foco=90)
                     for i in range(3)]
        # farol distante
        holder = {}
        m = mascara(BW, BH, lambda d, k: holder.setdefault("f", desenhar_farol(d, k, BW * 0.84, BH * hz + 4, BH * 0.13, BW * 0.05)))
        pintar(img, m, (6, 9, 15))
        lamp = holder["f"][0]
        self.feixe = Feixe(lamp, (BW, BH), BW * 0.9, AMBAR, periodo=3.0)
        # barco
        bx, by, bl = BW * 0.5, BH * 0.74, BW * 0.46
        com = p.get("pescador", True)

        def barco(d, k):
            d.polygon([((bx - bl / 2) * k, (by - 40) * k), ((bx + bl / 2) * k, (by - 55) * k),
                       ((bx + bl * 0.36) * k, (by + 40) * k), ((bx - bl * 0.38) * k, (by + 40) * k)], fill=255)
            d.line([bx * k, (by - 50) * k, (bx + 10) * k, (by - 420) * k], fill=255, width=int(8 * k))
            if com:
                px = bx - bl * 0.2
                d.ellipse([(px - 26) * k, (by - 215) * k, (px + 26) * k, (by - 160) * k], fill=255)
                d.polygon([((px - 45) * k, (by - 155) * k), ((px + 45) * k, (by - 155) * k),
                           ((px + 38) * k, (by - 45) * k), ((px - 38) * k, (by - 45) * k)], fill=255)
                d.line([(px + 40) * k, (by - 140) * k, (px + 95) * k, (by - 95) * k], fill=255, width=int(14 * k))
        pintar(img, mascara(BW, BH, barco), (4, 6, 10))
        self.lanterna = gauss(BW, BH, bx - bl * 0.2 + 100, by - 90, 40) if com else None
        p.setdefault("foco", (0.5, 0.6))
        return img

    def luzes(self, img, t, u):
        fase = (t * 5) % 3
        i = int(fase)
        a = fase - i
        agua = self.agua[i] * (1 - a) + self.agua[(i + 1) % 3] * a
        img += agua[..., None] * np.array([110, 130, 170], np.float32) * 0.65
        self.feixe.aplicar(img, t, 0.7)
        if self.lanterna is not None:
            img += self.lanterna[..., None] * AMBAR * (0.9 + 0.1 * math.sin(t * 23))


# ----------------------------------------------------------------- escada em espiral (vista de baixo)
class Escada(Cena):
    S = 2400

    def montar(self):
        S = self.S
        c = (S / 2, S / 2)
        img = np.zeros((S, S, 3), np.float32) + 4
        raios = [1500 * 0.82 ** k for k in range(26)]
        n = 18
        for k in range(len(raios) - 1):
            r0, r1 = raios[k], raios[k + 1]
            prof = k / len(raios)
            for sombra in (0, 1):
                def deg(d, kk, k=k, r0=r0, r1=r1, sombra=sombra):
                    for j in range(n):
                        if j % 2 != sombra:
                            continue
                        a0 = 2 * math.pi * j / n + k * 0.33
                        a1 = a0 + 2 * math.pi / n
                        pts = [(c[0] + r * math.cos(a), c[1] + r * math.sin(a)) for r, a in
                               ((r0, a0), (r0, a1), (r1, a1), (r1, a0))]
                        d.polygon([(x * kk, y * kk) for x, y in pts], fill=255)
                m = mascara(S, S, deg, ss=1)
                base = np.array([40, 46, 58], np.float32) * (0.35 + 1.1 * prof) * (1.0 if sombra else 0.6)
                pintar(img, m, base)
            aro = mascara(S, S, lambda d, kk, r=r1: d.ellipse([(c[0] - r) * kk, (c[1] - r) * kk, (c[0] + r) * kk,
                                                                (c[1] + r) * kk], outline=255, width=max(2, int(r * 0.03))), ss=1)
            pintar(img, aro, (3, 3, 6), 0.9)
        rf = raios[-1]
        img += gauss(S, S, c[0], c[1], rf * 1.2)[..., None] * np.array([255, 230, 190], np.float32) * 1.4
        img += gauss(S, S, c[0], c[1], rf * 6)[..., None] * AMBAR * 0.35
        yy, xx = np.ogrid[:S, :S]
        vin = np.clip(1.25 - np.hypot(xx - c[0], yy - c[1]) / (S * 0.55), 0, 1) ** 1.4
        img *= vin[..., None]
        return img

    def camera(self, u):
        e = suave(u)
        return 1.0 + 0.9 * e, self.S / 2, self.S / 2, 40 * u


# ----------------------------------------------------------------- janela com figura
class Janela(Cena):
    animada = True

    def montar(self):
        p, rng = self.p, self.rng
        img = grad_v(BH, BW, [(0, (12, 12, 18)), (1, (4, 4, 8))])
        img *= (0.75 + 0.5 * textura(BW, BH, rng, escala=6, blur=1.2))[..., None]
        x0, x1 = BW * 0.18, BW * 0.82
        yt, yb = BH * 0.30, BH * 0.80
        r = (x1 - x0) / 2
        cxw = (x0 + x1) / 2

        def vidro(d, k):
            d.rectangle([x0 * k, yt * k, x1 * k, yb * k], fill=255)
            d.ellipse([x0 * k, (yt - r) * k, x1 * k, (yt + r) * k], fill=255)
        mv = mascara(BW, BH, vidro)
        ceu = grad_v(BH, BW, [(0, (20, 30, 52)), (0.5, (36, 52, 80)), (1, (14, 20, 34))])
        ceu *= (0.8 + 0.4 * textura(BW, BH, rng, escala=30, blur=3))[..., None]
        img = img * (1 - mv[..., None]) + ceu * mv[..., None]
        self.figura = p.get("figura", True)
        if self.figura:
            fy = BH * 0.47

            def pessoa(d, k):
                d.ellipse([(cxw - 92) * k, (fy - 120) * k, (cxw + 92) * k, (fy + 110) * k], fill=255)
                d.rectangle([(cxw - 40) * k, (fy + 80) * k, (cxw + 40) * k, (fy + 170) * k], fill=255)
                d.polygon([((cxw - 260) * k, (yb + 10) * k), ((cxw - 215) * k, (fy + 210) * k),
                           ((cxw - 60) * k, (fy + 160) * k), ((cxw + 60) * k, (fy + 160) * k),
                           ((cxw + 215) * k, (fy + 210) * k), ((cxw + 260) * k, (yb + 10) * k)], fill=255)
                # braço erguido segurando a lanterna
                d.line([(cxw + 200) * k, (fy + 230) * k, (cxw + 250) * k, (fy + 420) * k], fill=255, width=int(70 * k))
                d.rectangle([(cxw + 225) * k, (fy + 410) * k, (cxw + 290) * k, (fy + 500) * k], fill=255)
            mp = mascara(BW, BH, pessoa) * mv
            pintar(img, mp, (5, 5, 8))
            self.luz = gauss(BW, BH, cxw + 257, fy + 455, 70)
            self.halo = gauss(BW, BH, cxw + 257, fy + 455, 380)
        else:
            self.luz = None
            img += gauss(BW, BH, cxw, BH * 0.4, 400)[..., None] * AZUL_LUA * 0.18 * mv[..., None]
        # gotas de condensação no vidro
        gotas = mascara(BW, BH, lambda d, k: [d.ellipse([(x - s) * k, (y - s) * k, (x + s) * k, (y + s) * k], fill=255)
                                               for x, y, s in [(rng.uniform(x0, x1), rng.uniform(yt - r, yb), rng.uniform(1, 4))
                                                               for _ in range(500)]]) * mv
        img += gotas[..., None] * 60

        def moldura(d, k):
            esp = 34
            d.rectangle([x0 * k, yt * k, x1 * k, yb * k], outline=255, width=int(esp * k))
            d.arc([x0 * k, (yt - r) * k, x1 * k, (yt + r) * k], 180, 360, fill=255, width=int(esp * k))
            d.rectangle([(cxw - 14) * k, (yt - r) * k, (cxw + 14) * k, yb * k], fill=255)
            d.rectangle([x0 * k, (BH * 0.56 - 14) * k, x1 * k, (BH * 0.56 + 14) * k], fill=255)
            d.rectangle([(x0 - 60) * k, yb * k, (x1 + 60) * k, (yb + 50) * k], fill=255)
        pintar(img, mascara(BW, BH, moldura), (20, 15, 12))
        self.mv = mv
        p.setdefault("foco", (0.55, 0.47))
        return img

    def luzes(self, img, t, u):
        if self.luz is None:
            return
        tremula = 0.85 + 0.1 * math.sin(t * 17) + 0.05 * math.sin(t * 41)
        img += self.luz[..., None] * np.array([255, 210, 140], np.float32) * 1.3 * tremula
        img += self.halo[..., None] * AMBAR * 0.45 * tremula


# ----------------------------------------------------------------- tempestade
class Tempestade(Cena):
    animada = True

    def montar(self):
        rng = self.rng
        hz = 0.55
        img = grad_v(BH, BW, [(0, (10, 12, 18)), (hz, (42, 48, 60)), (hz + 0.001, (14, 18, 24)), (1, (3, 4, 7))])
        nuvens = textura(BW, BH, rng, escala=60, blur=4)
        img[: int(BH * hz)] *= (0.5 + 0.9 * nuvens[: int(BH * hz)])[..., None]

        def ondas(semente):
            r2 = np.random.default_rng(semente)

            def d_(d, k):
                for i in range(90):
                    y = BH * hz + (BH * (1 - hz)) * (i / 90) ** 1.6
                    amp = 6 + 60 * (i / 90)
                    fase = r2.uniform(0, 6.28)
                    pts = [(x * k, (y + amp * math.sin(x / (60 + 3 * i) + fase)) * k) for x in range(0, BW + 20, 20)]
                    d.line(pts, fill=int(60 + 120 * (i / 90)), width=int((1 + 3 * i / 90) * k))
            return mascara(BW, BH, d_)
        self.ondas = [ondas(s) for s in range(3)]
        for bx in (0.2, 0.55, 0.8):
            ang = rng.uniform(-0.4, 0.4)

            def b(d, k, bx=bx, ang=ang):
                x, y, L = BW * bx, BH * hz + 6, 70
                d.polygon([((x - L) * k, (y - L * ang) * k), ((x + L) * k, (y + L * ang) * k),
                           ((x + L * 0.7) * k, (y + 22 + L * ang) * k), ((x - L * 0.7) * k, (y + 22 - L * ang) * k)], fill=255)
                d.line([x * k, y * k, (x + 40 * ang) * k, (y - 120) * k], fill=255, width=int(5 * k))
            pintar(img, mascara(BW, BH, b), (6, 7, 10))
        self.chuva = []
        for s in range(5):
            r2 = np.random.default_rng(100 + s)
            self.chuva.append(mascara(BW, BH, lambda d, k, r2=r2: [
                d.line([x * k, y * k, (x - 30) * k, (y + 110) * k], fill=int(r2.uniform(60, 160)), width=int(2 * k))
                for x, y in zip(r2.uniform(0, BW + 60, 700), r2.uniform(-100, BH, 700))], ss=1))
        r3 = np.random.default_rng(7)
        x, y = BW * 0.62, 0
        pts = [(x, y)]
        while y < BH * hz:
            x += r3.uniform(-60, 60)
            y += r3.uniform(40, 110)
            pts.append((x, y))
        raio = mascara(BW, BH, lambda d, k: d.line([(a * k, b * k) for a, b in pts], fill=255, width=int(7 * k)))
        self.raio = raio + np.asarray(Image.fromarray((raio * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(25)),
                                      np.float32) / 255.0 * 2.5
        self.p.setdefault("foco", (0.5, 0.52))
        return img

    def luzes(self, img, t, u):
        fase = (t * 4) % 3
        i = int(fase)
        a = fase - i
        o = self.ondas[i] * (1 - a) + self.ondas[(i + 1) % 3] * a
        img += o[..., None] * np.array([70, 80, 100], np.float32) * 0.5
        img += self.chuva[int(t * 30) % 5][..., None] * np.array([150, 160, 180], np.float32) * 0.45
        for inst in (0.12, 0.2, 0.62):
            dt = u * self.dur - inst * self.dur
            if 0 <= dt < 0.18:
                forca = 1 - dt / 0.18
                img *= 1 + 1.3 * forca
                img += self.raio[..., None] * np.array([210, 220, 255], np.float32) * forca


TIPOS = {"farol": Farol, "barco": Barco, "escada": Escada, "janela": Janela, "tempestade": Tempestade}


def criar_cena(cfg: dict, dur: float, seed: int, pasta_roteiro: Path | None = None) -> Cena:
    if cfg.get("imagem"):
        caminho = Path(cfg["imagem"])
        if not caminho.is_absolute() and pasta_roteiro:
            caminho = pasta_roteiro / caminho
        if caminho.exists():
            return ImagemExterna({**cfg, "imagem": caminho}, dur, seed)
    tipo = cfg.get("tipo", "farol")
    if tipo not in TIPOS:
        raise ValueError(f"Cena desconhecida: {tipo}. Use uma de {list(TIPOS)} ou informe 'imagem'.")
    return TIPOS[tipo](dict(cfg), dur, seed)
