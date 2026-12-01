"""Gera um vídeo vertical 1080x1920 (.mp4) a partir de um roteiro JSON.

Uso:
    python pipeline/gerar_video.py roteiros/00_teste_farol.json
    python pipeline/gerar_video.py roteiros/01_farol.json --versao parte2

Etapas: roteiro -> voz (Kokoro) -> cenas -> legendas -> trilha/efeitos -> ffmpeg.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audio  # noqa: E402
from cenas import H, W, criar_cena  # noqa: E402
import cenas_extra  # noqa: E402,F401  (registra espaço, cidade, floresta, corredor)
from gerar_imagens import caminho_imagem  # noqa: E402
from legendas import Legendas, selo  # noqa: E402
from voz import SR, falar  # noqa: E402

FPS = 30
RAIZ = Path(__file__).resolve().parent.parent


def pos_processo(rng_tiles, vinheta, img: Image.Image, i: int) -> bytes:
    a = np.asarray(img, np.int16)
    g = rng_tiles[(i // 2) % len(rng_tiles)]  # muda a cada 2 quadros: menos bits
    a = a + g[..., None]
    a = (a * vinheta[..., None]).astype(np.int16)
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


def preparar_pos():
    rng = np.random.default_rng(0)
    tiles = []
    for _ in range(6):
        pequeno = rng.normal(0, 4, (H // 3, W // 3)).astype(np.float32)
        tiles.append(np.asarray(Image.fromarray(pequeno, mode="F").resize((W, H), Image.NEAREST), np.int16))
    yy, xx = np.ogrid[:H, :W]
    d = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2))
    vinheta = np.clip(1.08 - 0.42 * d ** 2.2, 0.35, 1.0).astype(np.float32)
    return tiles, vinheta


def gerar(caminho_roteiro: Path, versao: str | None = None, saida: Path | None = None) -> Path:
    t_ini = time.time()
    roteiro = json.loads(caminho_roteiro.read_text(encoding="utf-8"))
    if "versoes" in roteiro:
        versao = versao or next(iter(roteiro["versoes"]))
        cenas_cfg = roteiro["versoes"][versao]
    else:
        versao = versao or "video"
        cenas_cfg = roteiro["cenas"]
    voz = roteiro.get("voz", "pm_alex")
    vel = roteiro.get("velocidade", 1.05)
    saida = saida or RAIZ / "saida" / f"{caminho_roteiro.stem}_{versao}.mp4"
    saida.parent.mkdir(parents=True, exist_ok=True)

    # 1) voz, cena a cena (a duração de cada cena = duração da fala)
    t = 0.25  # respiro mínimo antes da primeira palavra (o gancho entra quase imediato)
    trechos, palavras, efeitos = [], [], []
    voz_total = [np.zeros(int(t * SR), np.float32)]
    for c in cenas_cfg:
        tr = falar(c["fala"], voz, c.get("velocidade", vel), t, pausa_final=c.get("pausa", 0.22))
        trechos.append((t, tr.duracao, c))
        palavras += tr.palavras
        voz_total.append(tr.audio)
        if c.get("efeito") == "impacto":
            efeitos.append((t, audio.impacto(), 0.55))
        elif c.get("efeito") == "whoosh":
            efeitos.append((max(0, t - 0.25), audio.whoosh(), 0.35))
        t += tr.duracao
    final = roteiro.get("respiro_final", 0.9)
    duracao = t + final
    voz_audio = np.concatenate(voz_total)
    print(f"voz pronta: {duracao:.1f}s, {len(palavras)} palavras ({time.time() - t_ini:.0f}s)")

    # 2) trilha + efeitos
    mix = audio.mixar(voz_audio, duracao, efeitos, roteiro.get("humor", "misterio"))
    wav = saida.with_suffix(".wav")
    sf.write(wav, mix, audio.SR)

    # 3) cenas (cenas seguidas com o mesmo 'grupo' continuam o mesmo plano)
    blocos = []
    for i, (ini, dur, c) in enumerate(trechos):
        if i == len(trechos) - 1:
            dur += final
        if blocos and c.get("continua"):
            blocos[-1][1] += dur
        else:
            blocos.append([ini, dur, c, i])
    for b in blocos:
        cfg = dict(b[2])
        if not cfg.get("imagem") and cfg.get("prompt_imagem"):
            # usa a imagem de IA se ela já tiver sido gerada (ver gerar_imagens.py)
            cfg["imagem"] = str(caminho_imagem(caminho_roteiro.resolve(), cfg["prompt_imagem"]))
        b.append(criar_cena(cfg, b[1], seed=b[3], pasta_roteiro=caminho_roteiro.parent))
    print(f"cenas montadas: {len(blocos)} ({time.time() - t_ini:.0f}s)")

    # 4) quadros -> ffmpeg
    leg = Legendas(palavras)
    tiles, vinheta = preparar_pos()
    n_quadros = int(round(duracao * FPS))
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(wav),
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
           "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-movflags", "+faststart", "-shortest", str(saida)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    bi = 0
    marca = roteiro.get("selo", "")
    parte = re.match(r"parte(\d+)", versao)
    if parte:  # série: o selo mostra "ARQUIVO IMPOSSÍVEL · PARTE 1"
        marca = f"{marca} · Parte {parte.group(1)}" if marca else f"Parte {parte.group(1)}"
    for q in range(n_quadros):
        tq = q / FPS
        while bi + 1 < len(blocos) and tq >= blocos[bi + 1][0]:
            bi += 1
        ini, dur, cfg, _, cena = blocos[bi]
        img = cena.quadro(tq - ini)
        # clarão branco nas viradas marcadas com "impacto"
        dt = tq - ini
        if cfg.get("efeito") == "impacto" and dt < 0.15:
            img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), 0.7 * (1 - dt / 0.15))
        if q < 4:  # entrada quase instantânea: o gancho precisa aparecer já no 1º segundo
            img = Image.blend(Image.new("RGB", img.size), img, (q + 1) / 5)
        img = leg.desenhar(img, tq)
        img = selo(img, marca)
        proc.stdin.write(pos_processo(tiles, vinheta, img, q))
        if q % 150 == 0:
            print(f"  quadro {q}/{n_quadros} ({time.time() - t_ini:.0f}s)")
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg falhou")
    wav.unlink(missing_ok=True)
    print(f"pronto: {saida} ({duracao:.1f}s, gerado em {time.time() - t_ini:.0f}s)")
    return saida


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro", type=Path)
    ap.add_argument("--versao", default=None, help="parte1 ou parte2 (padrão: a primeira versão do roteiro)")
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args()
    gerar(a.roteiro, a.versao, a.saida)
