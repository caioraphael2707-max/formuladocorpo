"""Trilha ambiente e efeitos sonoros gerados por código.

Tudo é sintetizado aqui, então não há risco de direitos autorais (Content ID).
Se quiser trocar por música de biblioteca, use a Biblioteca de Áudio do YouTube
ou os sons comerciais do TikTok/Instagram na hora de postar.
"""
from __future__ import annotations

import numpy as np

SR = 48000


def _lowpass(x: np.ndarray, alpha: float) -> np.ndarray:
    """Filtro passa-baixa de 1 polo (vetorizado em blocos para ser rápido)."""
    from scipy.signal import lfilter  # scipy vem como dependência do kokoro/onnx
    return lfilter([alpha], [1, alpha - 1], x).astype(np.float32)


def _ruido_marrom(n: int, rng) -> np.ndarray:
    x = np.cumsum(rng.standard_normal(n).astype(np.float32))
    x -= _lowpass(x, 0.0005)  # remove deriva DC
    return x / (np.abs(x).max() + 1e-9)


def trilha(duracao: float, humor: str = "misterio", seed: int = 7) -> np.ndarray:
    """Drone tenso em tom menor + vento/mar. Retorna estéreo (n, 2)."""
    rng = np.random.default_rng(seed)
    n = int(duracao * SR)
    t = np.arange(n) / SR
    raiz = {"misterio": 55.0, "terror": 49.0, "fantasia": 65.4, "scifi": 58.3}.get(humor, 55.0)
    # acorde menor com leve desafinação para "respirar"
    freqs = [raiz, raiz * 1.5, raiz * 2, raiz * 2 * 1.189, raiz * 3]
    ganhos = [0.55, 0.25, 0.35, 0.18, 0.08]
    L = np.zeros(n, np.float32)
    R = np.zeros(n, np.float32)
    for f, g in zip(freqs, ganhos):
        lfo = 0.6 + 0.4 * np.sin(2 * np.pi * t * rng.uniform(0.05, 0.15) + rng.uniform(0, 6))
        L += g * lfo * np.sin(2 * np.pi * f * 0.998 * t)
        R += g * lfo * np.sin(2 * np.pi * f * 1.002 * t + 0.3)
    vento = _lowpass(_ruido_marrom(n, rng), 0.02) * (0.5 + 0.5 * np.sin(2 * np.pi * t * 0.07))
    L += 0.9 * vento
    R += 0.9 * np.roll(vento, 2400)
    # pulsação grave lenta (batida de coração), dá urgência
    pulso_t = (t % 1.6)
    pulso = np.exp(-pulso_t * 18) * np.sin(2 * np.pi * 42 * t) * 0.5
    pulso += np.exp(-np.clip(pulso_t - 0.28, 0, None) * 18) * (pulso_t > 0.28) * np.sin(2 * np.pi * 40 * t) * 0.35
    L += pulso
    R += pulso
    st = np.stack([L, R], axis=1)
    fade = np.minimum(1, np.minimum(t / 1.0, (duracao - t) / 1.5))[:, None]
    st *= np.clip(fade, 0, 1)
    return (st / (np.abs(st).max() + 1e-9) * 0.9).astype(np.float32)


def impacto(seed: int = 1) -> np.ndarray:
    """'Boom' grave para as viradas da história."""
    rng = np.random.default_rng(seed)
    d = 1.6
    t = np.arange(int(d * SR)) / SR
    f = 70 * np.exp(-t * 2.5) + 32
    fase = 2 * np.pi * np.cumsum(f) / SR
    boom = np.sin(fase) * np.exp(-t * 2.8)
    ruido = _lowpass(rng.standard_normal(len(t)).astype(np.float32), 0.08) * np.exp(-t * 9) * 2.0
    s = (boom + ruido).astype(np.float32)
    s /= np.abs(s).max()
    return np.stack([s, s], axis=1)


def whoosh(seed: int = 2) -> np.ndarray:
    """Sopro curto de transição."""
    rng = np.random.default_rng(seed)
    d = 0.5
    t = np.arange(int(d * SR)) / SR
    env = np.sin(np.pi * t / d) ** 2
    s = _lowpass(rng.standard_normal(len(t)).astype(np.float32), 0.15) * env
    s /= np.abs(s).max()
    return np.stack([s, np.roll(s, 300)], axis=1).astype(np.float32)


def para_48k(mono_24k: np.ndarray) -> np.ndarray:
    n = len(mono_24k)
    x_new = np.arange(n * 2) / 2.0
    return np.interp(x_new, np.arange(n), mono_24k).astype(np.float32)


def mixar(voz_24k: np.ndarray, duracao: float, efeitos: list[tuple[float, np.ndarray, float]],
          humor: str, volume_trilha: float = 0.16) -> np.ndarray:
    n = int(duracao * SR)
    voz = para_48k(voz_24k)
    voz = np.pad(voz, (0, max(0, n - len(voz))))[:n]
    mix = np.stack([voz, voz], axis=1) * 0.95
    mix += trilha(duracao, humor) * volume_trilha
    for inicio, som, ganho in efeitos:
        i = int(inicio * SR)
        if i >= n:
            continue
        j = min(n, i + len(som))
        mix[i:j] += som[: j - i] * ganho
    return np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1).astype(np.float32)
