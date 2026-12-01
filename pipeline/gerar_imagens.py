"""Imagens por IA para as cenas (substituem as cenas desenhadas por código).

Cada cena com `prompt_imagem` tem um arquivo esperado em
`roteiros/imagens/<id_do_roteiro>/<hash_do_prompt>.png`. Se o arquivo existir, o
gerar_video.py usa a imagem; se não, desenha a cena procedural. Ou seja: dá para trocar
cena por cena, aos poucos.

Modos:
  python pipeline/gerar_imagens.py --exportar
      Gera `roteiros/imagens/prompts.csv` com prompt + nome do arquivo de cada cena.
      Use com qualquer ferramenta (Midjourney, Leonardo, ChatGPT, Gemini...): gere a imagem
      e salve com o nome indicado na coluna `arquivo`.

  python pipeline/gerar_imagens.py --openai [--roteiro roteiros/01_farol.json]
      Gera automaticamente pela API de imagens da OpenAI (precisa de OPENAI_API_KEY).
      O modelo pode ser trocado com a variável IMAGEM_MODELO.
      ATENÇÃO: este modo não pôde ser testado no ambiente onde foi escrito (sem chave).
      Rode primeiro com 1 roteiro e confira o resultado e o custo.
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import json
import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA_ROTEIROS = RAIZ / "roteiros"


def caminho_imagem(roteiro: Path, prompt: str) -> Path:
    h = hashlib.sha1(prompt.encode("utf-8")).hexdigest()[:10]
    return roteiro.parent / "imagens" / roteiro.stem / f"{h}.png"


def cenas_com_prompt(roteiros: list[Path]):
    vistos = set()
    for r in roteiros:
        dados = json.loads(r.read_text(encoding="utf-8"))
        versoes = dados.get("versoes", {"curta": dados.get("cenas", [])})
        for nome, cenas in versoes.items():
            for i, c in enumerate(cenas):
                p = c.get("prompt_imagem")
                if not p:
                    continue
                arq = caminho_imagem(r, p)
                if arq in vistos:
                    continue  # curta e longa reaproveitam a mesma imagem
                vistos.add(arq)
                yield r, nome, i, c["fala"], p, arq


def exportar(roteiros):
    saida = PASTA_ROTEIROS / "imagens" / "prompts.csv"
    saida.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with saida.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["roteiro", "versao", "cena", "fala", "prompt", "arquivo", "ja_existe"])
        for r, versao, i, fala, p, arq in cenas_com_prompt(roteiros):
            w.writerow([r.stem, versao, i + 1, fala, p, str(arq.relative_to(RAIZ)), arq.exists()])
            n += 1
    print(f"{n} imagens únicas listadas em {saida.relative_to(RAIZ)}")


def openai(roteiros):
    import requests
    chave = os.environ.get("OPENAI_API_KEY")
    if not chave:
        raise SystemExit("Defina OPENAI_API_KEY.")
    modelo = os.environ.get("IMAGEM_MODELO", "gpt-image-1")
    for r, versao, i, fala, p, arq in cenas_com_prompt(roteiros):
        if arq.exists():
            continue
        print(f"gerando {arq.relative_to(RAIZ)} ...")
        resp = requests.post(
            "https://api.openai.com/v1/images/generations",
            headers={"Authorization": f"Bearer {chave}"},
            json={"model": modelo, "prompt": p, "size": "1024x1536", "n": 1},
            timeout=300,
        )
        resp.raise_for_status()
        item = resp.json()["data"][0]
        arq.parent.mkdir(parents=True, exist_ok=True)
        if item.get("b64_json"):
            arq.write_bytes(base64.b64decode(item["b64_json"]))
        else:
            arq.write_bytes(requests.get(item["url"], timeout=120).content)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--exportar", action="store_true")
    ap.add_argument("--openai", action="store_true")
    ap.add_argument("--roteiro", type=Path, action="append", help="limita a um roteiro (pode repetir)")
    a = ap.parse_args()
    lista = a.roteiro or sorted(p for p in PASTA_ROTEIROS.glob("*.json"))
    if a.openai:
        openai(lista)
    else:
        exportar(lista)
