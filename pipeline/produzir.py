"""Produz vídeos em lote e monta um "pacote de postagem" por vídeo.

    python pipeline/produzir.py                       # todos os roteiros, curta + longa
    python pipeline/produzir.py roteiros/05_*.json    # só alguns
    python pipeline/produzir.py --paralelo 2          # 2 vídeos ao mesmo tempo (cada um usa ~2 núcleos)

Saída em `saida/pacotes/<id>/`:
  <id>_curta.mp4   -> YouTube Shorts e Instagram Reels
  <id>_longa.mp4   -> TikTok (acima de 1 minuto, conta para o Programa de Recompensas)
  postagem.txt     -> título, descrição e hashtags prontos para copiar em cada plataforma
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PACOTES = RAIZ / "saida" / "pacotes"


def texto_postagem(r: dict) -> str:
    p = r["post"]
    tags = " ".join(p["hashtags"])
    return f"""=== YOUTUBE SHORTS ({r['id']}_curta.mp4) ===
Título: {p['titulo']} #shorts
Descrição:
{p['descricao']}
{tags} #shorts
Configuração: marcar "Conteúdo alterado ou sintético" = SIM se houver imagens realistas de IA.

=== INSTAGRAM REELS ({r['id']}_curta.mp4) ===
Legenda:
{p['titulo']} 👇
{p['descricao']}
{tags}
Configuração: ativar o rótulo "Informações de IA" se houver imagens realistas de IA.

=== TIKTOK ({r['id']}_longa.mp4) ===
Legenda:
{p['titulo']}
{p['descricao'].splitlines()[0]}
{tags} #fyp
Configuração: ativar "Conteúdo gerado por IA" nas opções de publicação.
"""


def renderizar(args):
    roteiro, versao, destino = args
    cmd = [sys.executable, str(RAIZ / "pipeline" / "gerar_video.py"), str(roteiro), "--versao", versao, "--saida", str(destino)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    dur = None
    if r.returncode == 0:
        sonda = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(destino)],
                               capture_output=True, text=True)
        dur = float(sonda.stdout.strip() or 0)
    return destino, versao, r.returncode, dur, (r.stdout + r.stderr)[-600:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiros", nargs="*", type=Path)
    ap.add_argument("--paralelo", type=int, default=1)
    ap.add_argument("--versoes", default="curta,longa")
    a = ap.parse_args()
    lista = a.roteiros or sorted(p for p in (RAIZ / "roteiros").glob("*.json") if not p.stem.startswith("00_"))
    tarefas = []
    for rp in lista:
        r = json.loads(rp.read_text(encoding="utf-8"))
        pasta = PACOTES / r["id"]
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / "postagem.txt").write_text(texto_postagem(r), encoding="utf-8")
        for v in a.versoes.split(","):
            if v in r.get("versoes", {}):
                tarefas.append((rp, v, pasta / f"{r['id']}_{v}.mp4"))
    print(f"{len(tarefas)} vídeos para renderizar")
    with ProcessPoolExecutor(max_workers=a.paralelo) as ex:
        for destino, versao, rc, dur, log in ex.map(renderizar, tarefas):
            status = "ok" if rc == 0 else "ERRO"
            aviso = ""
            if dur is not None:
                if versao == "longa" and dur < 61:
                    aviso = "  <-- ATENÇÃO: abaixo de 1 min, não conta no TikTok"
                elif versao == "curta" and not 30 <= dur <= 45:
                    aviso = "  <-- fora da faixa de 30 a 45 s"
            print(f"[{status}] {destino.relative_to(RAIZ)} {dur or 0:.1f}s{aviso}", flush=True)
            if rc != 0:
                print(log)


if __name__ == "__main__":
    main()
