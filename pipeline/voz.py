"""Narração: Microsoft Azure (vozes neurais pt-BR) ou Kokoro (offline, grátis, mais "robótica").

O motor é escolhido pelo nome da voz no roteiro:
  "pt-BR-AntonioNeural", "pt-BR-FranciscaNeural", ...  -> Azure (precisa de chave)
  "pm_alex", "pm_santa", "pf_dora"                     -> Kokoro (offline)

Azure: defina AZURE_SPEECH_KEY e AZURE_SPEECH_REGION (padrão: eastus) no seu computador.
Plano gratuito (F0): 500 mil caracteres por mês; cada parte de 1 minuto usa ~1.100.
Gera o áudio de cada cena e estima o tempo de cada palavra para as legendas.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
MODELO = RAIZ / "models" / "kokoro-v1.0.int8.onnx"
VOZES = RAIZ / "models" / "voices-v1.0.bin"
SR = 24000

_kokoro = None


def _carregar():
    global _kokoro
    if _kokoro is None:
        if not MODELO.exists():
            raise SystemExit("Modelo de voz não encontrado. Rode: bash baixar_modelos.sh")
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(str(MODELO), str(VOZES))
    return _kokoro


@dataclass
class Palavra:
    texto: str
    inicio: float  # segundos, relativo ao vídeo inteiro
    fim: float


@dataclass
class TrechoFalado:
    audio: np.ndarray
    duracao: float
    palavras: list[Palavra] = field(default_factory=list)


def _peso(palavra: str) -> float:
    """Peso aproximado do tempo falado: nº de vogais (≈ sílabas) + pausa de pontuação."""
    vogais = len(re.findall(r"[aeiouáéíóúâêôãõày]", palavra.lower()))
    if re.search(r"\d", palavra):  # números são falados por extenso: bem mais longos
        vogais = 3 * len(re.findall(r"\d", palavra))
    peso = max(vogais, 1) + 0.6
    if re.search(r"[.!?…]$", palavra):
        peso += 1.6
    elif re.search(r"[,;:]$", palavra):
        peso += 0.8
    return peso


def _regiao_com_voz(audio: np.ndarray) -> tuple[int, int]:
    env = np.abs(audio)
    limiar = max(env.max() * 0.04, 1e-4)
    idx = np.where(env > limiar)[0]
    if len(idx) == 0:
        return 0, len(audio)
    return int(idx[0]), int(idx[-1])


CACHE = RAIZ / "saida" / "cache_voz"


def _azure(texto: str, voz: str, velocidade: float) -> np.ndarray:
    """Síntese pela API REST do Azure Speech. Retorna áudio mono float32 a 24 kHz."""
    import os
    from xml.sax.saxutils import escape

    import requests
    regiao = os.environ.get("AZURE_SPEECH_REGION", "eastus")
    # Na nuvem do Claude a chave é injetada pelo proxy; no seu computador, use a variável de ambiente.
    chave = os.environ.get("AZURE_SPEECH_KEY", "injetada-pelo-proxy")
    taxa = f"{(velocidade - 1) * 100:+.0f}%"
    ssml = (f"<speak version='1.0' xml:lang='pt-BR'><voice name='{voz}'>"
            f"<prosody rate='{taxa}'>{escape(texto)}</prosody></voice></speak>")
    for tentativa in range(4):
        r = requests.post(
            f"https://{regiao}.tts.speech.microsoft.com/cognitiveservices/v1",
            headers={"Ocp-Apim-Subscription-Key": chave, "Content-Type": "application/ssml+xml",
                     "X-Microsoft-OutputFormat": "riff-24khz-16bit-mono-pcm", "User-Agent": "pipeline-videos"},
            data=ssml.encode("utf-8"), timeout=60)
        if r.status_code == 429:  # limite do plano grátis: espera e tenta de novo
            import time
            time.sleep(3 * (tentativa + 1))
            continue
        if r.status_code != 200:
            raise SystemExit(f"Azure respondeu {r.status_code}: {r.text[:300]}")
        break
    import io
    import soundfile as sf
    audio, sr = sf.read(io.BytesIO(r.content), dtype="float32")
    assert sr == SR, sr
    return audio


def _sintetizar(texto: str, voz: str, velocidade: float) -> np.ndarray:
    """Sintetiza com cache em disco: re-renderizar um vídeo não refaz a narração."""
    import hashlib
    chave = hashlib.sha1(f"{voz}|{velocidade}|{texto}".encode()).hexdigest()[:16]
    arq = CACHE / f"{chave}.npy"
    if arq.exists():
        return np.load(arq)
    if voz.startswith("pt-BR-") or voz.startswith("pt-PT-"):
        audio = _azure(texto, voz, velocidade)
    else:
        audio, sr = _carregar().create(texto, voice=voz, speed=velocidade, lang="pt-br")
        assert sr == SR
        audio = np.asarray(audio, dtype=np.float32)
    CACHE.mkdir(parents=True, exist_ok=True)
    np.save(arq, audio)
    return audio


def falar(texto: str, voz: str, velocidade: float, inicio_global: float,
          pausa_final: float = 0.22) -> TrechoFalado:
    audio = _sintetizar(texto, voz, velocidade)
    a, b = _regiao_com_voz(audio)
    audio = np.concatenate([audio[max(a - 600, 0):b + 1200],
                            np.zeros(int(pausa_final * SR), np.float32)])
    fala_ini = min(a, 600) / SR
    fala_fim = fala_ini + (b - a) / SR

    palavras = texto.split()
    pesos = np.array([_peso(p) for p in palavras])
    cortes = np.concatenate([[0], np.cumsum(pesos)]) / pesos.sum()
    span = fala_fim - fala_ini
    lista = []
    for i, p in enumerate(palavras):
        ini = inicio_global + fala_ini + cortes[i] * span
        fim = inicio_global + fala_ini + cortes[i + 1] * span
        lista.append(Palavra(p, ini, fim))
    return TrechoFalado(audio=audio, duracao=len(audio) / SR, palavras=lista)
