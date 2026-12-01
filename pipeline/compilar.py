"""Junta as histórias completas (Parte 1 + Parte 2, versões longas) num vídeo de YouTube com capítulos.

Vídeos longos contam HORAS ASSISTIDAS para o Programa de Parcerias, o que os Shorts não contam.

    python pipeline/compilar.py saida/pacotes/01_farol saida/pacotes/05_lua_sumisse ... --nome vol1
    python pipeline/compilar.py --todos --nome vol1

Gera saida/compilacoes/<nome>.mp4 e <nome>_descricao.txt (com os capítulos prontos para colar).
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def duracao(arq: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def mmss(s: float) -> str:
    return f"{int(s // 60):02d}:{int(s % 60):02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pacotes", nargs="*", type=Path)
    ap.add_argument("--todos", action="store_true")
    ap.add_argument("--nome", default="compilacao")
    a = ap.parse_args()
    pacotes = sorted((RAIZ / "saida" / "pacotes").iterdir()) if a.todos else a.pacotes
    videos, capitulos, t = [], [], 0.0
    for p in pacotes:
        partes = [p / f"{p.name}_parte1_longa.mp4", p / f"{p.name}_parte2_longa.mp4"]
        if not all(v.exists() for v in partes):
            partes = [p / f"{p.name}_longa.mp4"]  # formato antigo, sem partes
        if not all(v.exists() for v in partes):
            print(f"pulando {p.name} (sem versão longa)")
            continue
        r = json.loads((RAIZ / "roteiros" / f"{p.name}.json").read_text(encoding="utf-8"))
        capitulos.append(f"{mmss(t)} {r['titulo']}")
        for v in partes:  # no vídeo longo, a história aparece inteira (parte 1 + parte 2)
            videos.append(v)
            t += duracao(v)
    if not videos:
        raise SystemExit("nenhum vídeo encontrado")
    destino = RAIZ / "saida" / "compilacoes" / f"{a.nome}.mp4"
    destino.parent.mkdir(parents=True, exist_ok=True)
    lista = destino.with_suffix(".txt")
    lista.write_text("".join(f"file '{v.resolve()}'\n" for v in videos))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-c", "copy", "-movflags", "+faststart", str(destino)], check=True)
    lista.unlink()
    desc = ("Os casos mais estranhos do Arquivo Impossível, em sequência. Assista no escuro. 🕯️\n\n"
            "Capítulos:\n" + "\n".join(capitulos) +
            "\n\n🎙️ Narração e imagens geradas com IA. Contos de ficção e perguntas 'E se...?' com fontes nas descrições dos vídeos originais.")
    destino.with_name(f"{a.nome}_descricao.txt").write_text(desc, encoding="utf-8")
    print(f"ok: {destino.relative_to(RAIZ)} ({mmss(t)})")


if __name__ == "__main__":
    main()
