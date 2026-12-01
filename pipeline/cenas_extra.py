"""Mais cenas procedurais: espaço, cidade, floresta e corredor.

Importar este módulo registra os tipos em `cenas.TIPOS`.
"""
from __future__ import annotations

import math

import numpy as np

import cenas
from cenas import (AMBAR, AZUL_LUA, BH, BW, Cena, estrelas, gauss, grad_v, mascara, pintar, textura)


# ----------------------------------------------------------------- espaço / planeta
class Espaco(Cena):
    def montar(self):
        p, rng = self.p, self.rng
        img = np.zeros((BH, BW, 3), np.float32) + np.array([2, 3, 8], np.float32)
        neb = textura(BW, BH, rng, escala=16, blur=7) ** 2.2
        img += neb[..., None] * np.array(p.get("nebulosa", [70, 40, 120]), np.float32) * 0.9
        estrelas(img, rng, 900, BH)
        if p.get("sol"):
            sx, sy = BW * 0.5, BH * 0.22
            img += gauss(BW, BH, sx, sy, 60)[..., None] * np.array([255, 240, 200], np.float32) * 3
            img += gauss(BW, BH, sx, sy, 380)[..., None] * np.array([255, 170, 80], np.float32) * 0.6
        if p.get("planeta", True):
            r = BW * 0.95
            cx, cy = BW * 0.5, BH * p.get("horizonte", 0.72) + r
            m = mascara(BW, BH, lambda d, k: d.ellipse([(cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k], fill=255))
            yy, xx = np.ogrid[:BH, :BW]
            luz = np.clip(1 - np.hypot(xx - (cx - r * 0.4), yy - (cy - r * 1.05)) / (r * 1.5), 0, 1)
            base = np.array(p.get("cor_planeta", [30, 80, 150]), np.float32)
            nuvens = textura(BW, BH, rng, escala=14, blur=2)
            sup = base[None, None] * (0.1 + 1.3 * luz[..., None]) + (nuvens[..., None] > 0.6) * 140 * luz[..., None]
            img = img * (1 - m[..., None]) + sup * m[..., None]
            borda = gauss(BW, 1, cx, 0, r * 1.04)  # não usado; mantém API simples
            atm = np.clip(1 - np.abs(np.hypot(xx - cx, yy - cy) - r) / 40, 0, 1)
            img += atm[..., None] * np.array([90, 160, 255], np.float32) * (0.3 + 0.9 * luz[..., None])
            if p.get("noite_cidades"):
                pts = rng.random((BH // 8, BW // 8)) > 0.985
                luzes = np.kron(pts, np.ones((8, 8)))[:BH, :BW] * m * (1 - luz) ** 2
                img += luzes[..., None] * AMBAR * 0.9
            del borda
        if p.get("lua"):
            lx, ly, lr = BW * 0.72, BH * 0.32, 110
            ml = mascara(BW, BH, lambda d, k: d.ellipse([(lx - lr) * k, (ly - lr) * k, (lx + lr) * k, (ly + lr) * k], fill=255))
            yy, xx = np.ogrid[:BH, :BW]
            sombra = np.clip(1 - np.hypot(xx - (lx - lr * 0.5), yy - (ly - lr * 0.5)) / (lr * 1.8), 0, 1)
            cra = textura(BW, BH, rng, escala=5, blur=1.5)
            sup = np.array([200, 200, 205], np.float32) * (0.15 + 1.0 * sombra[..., None]) * (0.75 + 0.35 * cra[..., None])
            img = img * (1 - ml[..., None]) + sup * ml[..., None]
        self.p.setdefault("foco", (0.5, 0.5))
        return img


# ----------------------------------------------------------------- cidade à noite
class Cidade(Cena):
    animada = True

    def montar(self):
        p, rng = self.p, self.rng
        hz = 0.74
        img = grad_v(BH, BW, [(0, (4, 5, 14)), (0.5, (16, 16, 36)), (hz, (58, 38, 70)), (1, (6, 5, 10))])
        estrelas(img, rng, 120, BH * 0.35)
        for camada, cor, hmin, hmax in ((0, (22, 22, 38), 0.18, 0.36), (1, (6, 6, 12), 0.10, 0.44)):
            predios = []
            x = -30.0
            while x < BW:
                w = rng.uniform(90, 210)
                h = rng.uniform(hmin, hmax) * BH
                predios.append((x, BH * hz - h, x + w))
                x += w + rng.uniform(-10, 18)
            pintar(img, mascara(BW, BH, lambda d, k, pr=predios: [
                d.rectangle([a * k, top * k, b * k, BH * k], fill=255) for a, top, b in pr]), cor)
            if camada == 1:
                self.predios = predios
        grupos = 8
        janelas = [[] for _ in range(grupos)]
        for a, top, b in self.predios:
            for jy in np.arange(top + 30, BH * hz - 30, 46):
                for jx in np.arange(a + 18, b - 30, 34):
                    if rng.random() < 0.33:
                        janelas[rng.integers(grupos)].append((jx, jy))
        mascaras = [mascara(BW, BH, lambda d, k, js=js: [d.rectangle([x * k, y * k, (x + 16) * k, (y + 24) * k], fill=255)
                                                         for x, y in js], ss=1) for js in janelas]
        self.apagando = p.get("apagando", False)
        self.unica = None
        if p.get("uma_janela"):
            a, top, b = self.predios[len(self.predios) // 2]
            x, y = (a + b) / 2 - 8, top + 120
            self.unica = mascara(BW, BH, lambda d, k: d.rectangle([x * k, y * k, (x + 16) * k, (y + 24) * k], fill=255), ss=1)
            self.unica_brilho = gauss(BW, BH, x + 8, y + 12, 60)
        if self.apagando:
            self.niveis = []
            soma = np.zeros((BH, BW), np.float32)
            for m in reversed(mascaras):
                soma = soma + m
                self.niveis.append(soma.copy())
            self.niveis.reverse()  # niveis[g] = grupos g..fim acesos
        else:
            total = sum(mascaras)
            if not p.get("tudo_apagado"):
                img += total[..., None] * AMBAR * 0.85
            self.niveis = None
        p.setdefault("foco", (0.5, 0.55))
        return img

    def luzes(self, img, t, u):
        if self.niveis is not None:
            g = int(u * 1.25 * len(self.niveis))
            if g < len(self.niveis):
                img += self.niveis[g][..., None] * AMBAR * 0.85
        if self.unica is not None:
            img += (self.unica + self.unica_brilho * 0.6)[..., None] * np.array([255, 230, 170], np.float32) * (0.9 + 0.1 * math.sin(t * 9))


# ----------------------------------------------------------------- floresta com neblina
class Floresta(Cena):
    animada = True

    def montar(self):
        p, rng = self.p, self.rng
        img = grad_v(BH, BW, [(0, (3, 7, 12)), (0.55, (24, 38, 48)), (1, (4, 6, 8))])
        estrelas(img, rng, 200, BH * 0.4)
        lua = (BW * 0.68, BH * 0.17)
        img += gauss(BW, BH, *lua, 220)[..., None] * AZUL_LUA * 0.3
        img += mascara(BW, BH, lambda d, k: d.ellipse([(lua[0] - 55) * k, (lua[1] - 55) * k, (lua[0] + 55) * k,
                                                         (lua[1] + 55) * k], fill=255))[..., None] * 215
        nevoa_cor = np.array([60, 78, 90], np.float32)
        for prof, cor in enumerate([(26, 38, 46), (13, 20, 26), (4, 6, 9)]):
            base = BH * (0.6 + 0.12 * prof)
            esc = 0.6 + 0.55 * prof
            arvores = []
            x = -60.0
            while x < BW + 60:
                arvores.append((x, rng.uniform(0.18, 0.32) * BH * esc, rng.uniform(70, 120) * esc))
                x += rng.uniform(40, 110) * esc

            def pinheiros(d, k, arv=arvores, base=base):
                for x, h, w in arv:
                    d.rectangle([(x - w * 0.06) * k, (base - h * 0.2) * k, (x + w * 0.06) * k, BH * k], fill=255)
                    for n in range(4):
                        topo = base - h + n * h * 0.2
                        larg = w * (0.45 + 0.3 * n)
                        d.polygon([(x * k, topo * k), ((x - larg) * k, (topo + h * 0.35) * k),
                                   ((x + larg) * k, (topo + h * 0.35) * k)], fill=255)
                d.rectangle([0, (base - 40) * k, BW * k, BH * k], fill=255)
            pintar(img, mascara(BW, BH, pinheiros), cor)
            if prof < 2:
                faixa = np.clip(1 - np.abs(np.arange(BH) - base) / (BH * 0.12), 0, 1).astype(np.float32)
                pintar(img, np.repeat(faixa[:, None], BW, axis=1), nevoa_cor, 0.35)
        self.luz = None
        if p.get("luz"):
            lx, ly = BW * p.get("luz_x", 0.36), BH * 0.8
            self.luz = gauss(BW, BH, lx, ly, 16) * 1.6 + gauss(BW, BH, lx, ly, 120) * 0.35
        self.neblina = textura(BW * 2, BH, rng, escala=50, blur=3)
        rampa = np.clip((np.arange(BH) - BH * 0.5) / (BH * 0.3), 0, 1).astype(np.float32)
        self.rampa = rampa[:, None]
        p.setdefault("foco", (0.5, 0.55))
        return img

    def luzes(self, img, t, u):
        off = int(t * 35) % BW
        f = self.neblina[:, off:off + BW] * self.rampa * 0.45
        pintar(img, f, (70, 86, 98))
        if self.luz is not None:
            img += self.luz[..., None] * AMBAR * (0.85 + 0.15 * math.sin(t * 13))


# ----------------------------------------------------------------- corredor / biblioteca
class Corredor(Cena):
    animada = True

    def montar(self):
        p, rng = self.p, self.rng
        vx, vy = BW * 0.5, BH * 0.46
        ew, eh = BW * 0.2, BH * 0.17
        ex0, ex1, ey0, ey1 = vx - ew / 2, vx + ew / 2, vy - eh / 2, vy + eh / 2
        img = np.zeros((BH, BW, 3), np.float32)
        tom = np.array(p.get("cor", [46, 40, 36]), np.float32)
        yy, xx = np.ogrid[:BH, :BW]
        prox = np.clip(np.maximum(np.abs(xx - vx) / (BW / 2), np.abs(yy - vy) / (BH / 2)), 0, 1)
        sombra = (0.25 + 0.75 * (1 - prox) ** 0.8)
        superficies = [
            ([(0, 0), (ex0, ey0), (ex0, ey1), (0, BH)], 0.8),          # parede esquerda
            ([(BW, 0), (ex1, ey0), (ex1, ey1), (BW, BH)], 0.7),        # parede direita
            ([(0, 0), (BW, 0), (ex1, ey0), (ex0, ey0)], 0.45),         # teto
            ([(0, BH), (BW, BH), (ex1, ey1), (ex0, ey1)], 0.6),        # chão
            ([(ex0, ey0), (ex1, ey0), (ex1, ey1), (ex0, ey1)], 0.35),  # parede do fundo
        ]
        for pts, fator in superficies:
            m = mascara(BW, BH, lambda d, k, pts=pts: d.polygon([(x * k, y * k) for x, y in pts], fill=255))
            img += m[..., None] * tom * fator
        img *= sombra[..., None]
        if p.get("estantes"):
            def livros(d, k):
                for lado in (-1, 1):
                    for i in range(40):
                        z = i / 40
                        x = vx + lado * (BW / 2) * (1 - z) ** 1.2
                        x2 = vx + lado * (BW / 2) * (1 - (z + 0.02)) ** 1.2
                        hh = (BH / 2) * (1 - z) ** 1.2
                        for s in range(5):
                            y0 = vy - hh * 0.9 + s * hh * 0.38
                            d.rectangle([min(x, x2) * k, y0 * k, max(x, x2) * k, (y0 + hh * 0.3) * k], fill=int(rng.uniform(60, 255)))
            mlv = mascara(BW, BH, livros, ss=1)
            cores = textura(BW, BH, rng, escala=4, blur=0.5)
            img = img * (1 - 0.7 * mlv[..., None]) + mlv[..., None] * (np.array([110, 50, 35], np.float32) * (1 - cores[..., None])
                                                                       + np.array([40, 60, 80], np.float32) * cores[..., None]) * sombra[..., None]
        # linhas do piso
        pintar(img, mascara(BW, BH, lambda d, k: [d.line([vx * k, ey1 * k, (BW * i / 10) * k, BH * k], fill=255, width=int(3 * k))
                                                  for i in range(-4, 15)]), (0, 0, 0), 0.3)
        # porta no fundo
        dw, dh = ew * 0.42, eh * 0.78
        dx0, dy1 = vx - dw / 2, ey1
        self.porta_aberta = p.get("porta_aberta", False)
        mp = mascara(BW, BH, lambda d, k: d.rectangle([dx0 * k, (dy1 - dh) * k, (dx0 + dw) * k, dy1 * k], fill=255))
        if self.porta_aberta:
            pintar(img, mp, (255, 240, 210))
            self.luz_porta = gauss(BW, BH, vx, dy1 - dh / 2, dw * 1.3) * 0.7
            if p.get("figura"):
                fx = vx
                self.figura = mascara(BW, BH, lambda d, k: (
                    d.ellipse([(fx - 16) * k, (dy1 - dh * 0.92) * k, (fx + 16) * k, (dy1 - dh * 0.76) * k], fill=255),
                    d.polygon([((fx - 30) * k, (dy1 - dh * 0.74) * k), ((fx + 30) * k, (dy1 - dh * 0.74) * k),
                               ((fx + 24) * k, dy1 * k), ((fx - 24) * k, dy1 * k)], fill=255)))
        else:
            pintar(img, mp, (14, 10, 8))
            self.luz_porta = mascara(BW, BH, lambda d, k: d.rectangle([dx0 * k, (dy1 - 4) * k, (dx0 + dw) * k, dy1 * k], fill=255)) \
                + gauss(BW, BH, vx, dy1, dw * 0.6) * 0.5
        self.lampadas = [gauss(BW, BH, vx, vy - (BH / 2) * (1 - z) ** 1.2 * 0.92, 90 * (1 - z) + 10) for z in (0.1, 0.45, 0.75)]
        p.setdefault("foco", (0.5, 0.47))
        return img

    def luzes(self, img, t, u):
        for i, g in enumerate(self.lampadas):
            pisca = 1.0
            if i == 0 and self.p.get("pisca", True):
                pisca = 0.15 if (math.sin(t * 7) > 0.85 or math.sin(t * 2.3) > 0.97) else 1.0
            img += g[..., None] * np.array([255, 225, 170], np.float32) * 0.9 * pisca
        forca = 1.2 if self.porta_aberta else 0.9 + 0.3 * math.sin(t * 3)
        img += self.luz_porta[..., None] * np.array([255, 210, 150], np.float32) * forca
        if getattr(self, "figura", None) is not None:
            pintar(img, self.figura, (8, 6, 6))


cenas.TIPOS.update({"espaco": Espaco, "cidade": Cidade, "floresta": Floresta, "corredor": Corredor})
