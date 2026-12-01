"""Gera o calendário de 30 dias (CSV para planilha + Markdown para leitura).

    python calendario/gerar_calendario.py --inicio 2026-12-07
"""
from __future__ import annotations

import argparse
import csv
import json
from datetime import date, timedelta
from pathlib import Path

PASTA = Path(__file__).parent
ROTEIROS = PASTA.parent / "roteiros"
DIAS_SEMANA = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]

TAGS = {
    "A": ["#conto", "#misterio", "#suspense", "#historias", "#ficcao", "#arquivoimpossivel"],
    "B": ["#ese", "#curiosidades", "#ciencia", "#vocesabia", "#arquivoimpossivel"],
    "C": ["#conto", "#fantasia", "#ficcao", "#mundoimaginario", "#arquivoimpossivel"],
}
AVISO_FICCAO = "Conto de ficção do Arquivo Impossível. 🎙️ Narração e imagens geradas com IA."
AVISO_CIENCIA = "🎙️ Narração e imagens geradas com IA. Fontes na descrição completa."

# 20 ideias novas (ainda sem roteiro). Cada uma: (linha, título, gancho, virada)
IDEIAS = {
    "11": ("A", "O GPS que mandou virar onde não existe estrada", "O GPS mandou virar à esquerda. Não tinha estrada nenhuma ali.",
           "A estrada aparece, leva até a casa dele, e lá dentro o jantar está servido para alguém que ainda vai chegar."),
    "12": ("A", "A foto de formatura com uma pessoa a mais", "Na foto da minha formatura, tem 31 pessoas. A turma tinha 30.",
           "Todos os anos, o desconhecido aparece um pouco mais perto da câmera. Este ano, ele está na frente de todos."),
    "13": ("A", "O vizinho que se mudou ontem há 30 anos", "O caminhão de mudança parou na casa ao lado. Ela está vazia desde 1996.",
           "O novo vizinho entrega um bolo e diz: 'sua mãe pediu pra te dar'. A mãe dele morreu em 1996."),
    "14": ("A", "A mensagem que chegou antes de ser enviada", "Recebi uma mensagem da minha irmã às 21h. Ela só escreveu às 21h05.",
           "A próxima mensagem já chegou. É de amanhã. E diz só: 'não pega o carro'."),
    "15": ("A", "O ônibus da 0h17 que não está em nenhuma linha", "Todo dia, às 0h17, passa um ônibus que não existe em nenhuma linha.",
           "Os passageiros são sempre os mesmos. Ontem, tinha um lugar vago. Com o nome dele escrito."),
    "16": ("A", "A criança que desenhava o futuro", "Minha filha desenha o que vai acontecer no dia seguinte. Sempre acerta.",
           "Hoje ela desenhou a família inteira na mesa do jantar. E uma pessoa a mais, sorrindo, atrás de mim."),
    "17": ("A", "O relógio da praça que anda para trás", "O relógio da praça anda pra trás desde 1958. Ninguém conserta.",
           "Quem acerta o relógio ganha um dia de volta. O último que tentou ainda tem 8 anos."),
    "18": ("B", "E se a Terra parasse de girar por 1 segundo?", "E se a Terra parasse de girar por um segundo?",
           "Tudo que não está preso continuaria a mais de 1.600 km/h no Equador. O 'segundo' seria o pior da história."),
    "19": ("B", "E se você vivesse 1.000 anos?", "E se você vivesse mil anos?",
           "Você veria a língua portuguesa mudar tanto que não entenderia seus próprios netos de 600 anos depois."),
    "20": ("B", "E se os oceanos secassem?", "E se toda a água dos oceanos sumisse agora?",
           "O ponto mais fundo do Brasil viraria um cânion gigante, e o mapa do mundo ficaria irreconhecível."),
    "21": ("B", "E se a gravidade caísse pela metade?", "E se a gravidade caísse pela metade hoje?",
           "Você pularia o dobro, mas a atmosfera começaria, devagar, a escapar para o espaço."),
    "22": ("B", "E se a internet acabasse no mundo inteiro?", "E se a internet acabasse no mundo inteiro agora?",
           "O primeiro problema não seriam as redes sociais. Seriam os caixas, os hospitais e os caminhões de comida."),
    "23": ("B", "E se um dia na Terra durasse 1 ano?", "E se um dia na Terra durasse um ano inteiro?",
           "Seis meses de sol direto, seis meses de noite. Existe um planeta assim: Mercúrio chega perto."),
    "24": ("C", "O país onde o tempo é a moeda", "Nesse país, ninguém paga com dinheiro. Paga com minutos da própria vida.",
           "Os ricos vivem séculos. E o homem mais pobre da cidade é o único que nunca olha o relógio."),
    "25": ("C", "A ilha onde ninguém consegue esquecer", "Nessa ilha, ninguém consegue esquecer nada. Nada mesmo.",
           "O maior presente que se pode dar lá é um segredo que a outra pessoa possa perder."),
    "26": ("C", "O mundo onde as estrelas são buracos no céu", "Nesse mundo, as estrelas não são sóis. São furos no céu.",
           "Uma criança tampa um com o dedo e, do outro lado, alguém tampa de volta."),
    "27": ("C", "A cidade onde chove para cima", "Nessa cidade, a chuva sai do chão e cai pro céu.",
           "Quem chora lá vê as lágrimas subirem. E as nuvens da cidade são feitas de tristeza antiga."),
    "28": ("C", "O hotel onde cada andar é um ano diferente", "Nesse hotel, cada andar é um ano. O térreo é hoje.",
           "Um hóspede sobe até o andar 80 para ver o próprio futuro. A camareira pede pra ele não subir mais um."),
    "29": ("C", "A vila onde os sonhos viram objetos", "Nessa vila, o que você sonha amanhece no seu quarto.",
           "Todo mundo tem medo do menino que nunca acorda com nada. Até descobrirem o que ele sonha."),
    "30": ("C", "A estrada onde dirigir de ré volta no tempo", "Nessa estrada, quem dirige de ré volta no tempo. Um minuto por metro.",
           "Um homem dá ré a noite inteira para salvar alguém. E chega antes de conhecer essa pessoa."),
}

# ordem: dias 1-14 alternam A/B/C (teste); dias 15-30 completam as ideias
ORDEM = ["01", "05", "08", "02", "06", "09", "03", "07", "10", "04", "18", "24", "11", "19",
         "12", "25", "20", "13", "26", "14", "21", "27", "15", "28", "22", "16", "29", "23", "17", "30"]


def carregar_roteiros():
    out = {}
    for p in ROTEIROS.glob("*.json"):
        r = json.loads(p.read_text(encoding="utf-8"))
        if "post" in r:
            out[p.stem.split("_")[0]] = (p, r)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inicio", default=None, help="data do dia 1 (AAAA-MM-DD). Padrão: próxima segunda.")
    a = ap.parse_args()
    hoje = date.today()
    inicio = date.fromisoformat(a.inicio) if a.inicio else hoje + timedelta(days=(7 - hoje.weekday()) % 7 or 7)
    roteiros = carregar_roteiros()
    linhas = []
    for i, num in enumerate(ORDEM):
        dia = inicio + timedelta(days=i)
        if num in roteiros:
            p, r = roteiros[num]
            linha = r["linha"][0]
            titulo = r["post"]["titulo"]
            desc = r["post"]["descricao"].splitlines()[0]
            status = f"roteiro pronto: roteiros/{p.name}"
            gancho = r["versoes"]["curta"][0]["fala"]
        else:
            linha, titulo, gancho, virada = IDEIAS[num]
            desc = virada.split(".")[0] + "..." if linha != "B" else "A resposta é mais estranha do que parece."
            status = "ideia: pedir roteiro"
        aviso = AVISO_CIENCIA if linha == "B" else AVISO_FICCAO
        tags = " ".join(TAGS[linha])
        fase = "teste (dias 1-14)" if i < 14 else "escala (reponderar no dia 15)"
        linhas.append({
            "dia": i + 1, "data": dia.isoformat(), "semana": DIAS_SEMANA[dia.weekday()], "fase": fase,
            "linha": linha, "caso": f"#{num}", "status": status, "gancho_2s": gancho,
            "tiktok_18h30_versao_longa": f"{titulo} | {desc} {tags} #fyp",
            "reels_19h_versao_curta": f"{titulo} 👇\n{desc}\n{aviso}\n{tags}",
            "shorts_19h30_versao_curta_titulo": f"{titulo} #shorts",
            "shorts_descricao": f"{desc}\n{aviso}\n{tags} #shorts",
            "retencao_%": "", "compart+salv_por_1000": "", "seguidores_por_1000": "",
        })
    # compilação longa semanal no YouTube (a partir da semana 3)
    extras = []
    for dia_n in (21, 28):
        d = inicio + timedelta(days=dia_n - 1)
        extras.append({"dia": dia_n, "data": d.isoformat(), "semana": DIAS_SEMANA[d.weekday()], "fase": "vídeo longo",
                       "linha": "mix", "caso": "compilação", "status": "python pipeline/compilar.py",
                       "gancho_2s": "Os casos mais estranhos do Arquivo Impossível",
                       "tiktok_18h30_versao_longa": "", "reels_19h_versao_curta": "",
                       "shorts_19h30_versao_curta_titulo": f"10 casos impossíveis para assistir no escuro | Arquivo Impossível Vol. {1 if dia_n == 21 else 2}",
                       "shorts_descricao": "Compilação dos contos e perguntas da semana. Capítulos na descrição. 🎙️ Narração e imagens geradas com IA.",
                       "retencao_%": "", "compart+salv_por_1000": "", "seguidores_por_1000": ""})
    todas = sorted(linhas + extras, key=lambda x: (x["dia"], x["caso"] == "compilação"))

    with (PASTA / "calendario_30_dias.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(todas[0].keys()))
        w.writeheader()
        w.writerows(todas)

    md = [f"# Calendário de 30 dias: Arquivo Impossível\n",
          f"Início: **{inicio.strftime('%d/%m/%Y')}** (segunda). Horários de Brasília: TikTok 18h30 (versão longa), "
          "Reels 19h e Shorts 19h30 (versão curta). Ajuste os horários depois de 2 semanas, pelo painel de "
          "\"quando seus seguidores estão online\" de cada plataforma.\n",
          "Linhas: **A** = Contos · **B** = E se...? · **C** = Mundos impossíveis. "
          "Planilha completa, com legendas por plataforma e colunas de métricas: `calendario_30_dias.csv`.\n",
          "| Dia | Data | Linha | Caso | Título | Gancho (primeiros 2 s) | Status |", "|---|---|---|---|---|---|---|"]
    for x in todas:
        titulo = x["shorts_19h30_versao_curta_titulo"].replace(" #shorts", "")
        md.append(f"| {x['dia']} | {x['data'][8:]}/{x['data'][5:7]} ({x['semana']}) | {x['linha']} | {x['caso']} | "
                  f"{titulo} | {x['gancho_2s']} | {x['status']} |")
    md.append("\n## Hashtags por linha\n")
    for k, v in TAGS.items():
        md.append(f"- **{k}:** {' '.join(v)}")
    md.append("\nUse de 3 a 6 hashtags. Mais do que isso não ajuda e pode parecer spam. "
              "Some 1 ou 2 hashtags específicas do tema (ex.: #farol, #lua).")
    md.append("\n## Ideias 11 a 30 (roteiros a escrever)\n")
    for num, (lin, tit, gan, vir) in IDEIAS.items():
        md.append(f"- **#{num} ({lin}) {tit}.** Gancho: \"{gan}\" Virada: {vir}")
    (PASTA / "calendario_30_dias.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"calendário gerado a partir de {inicio}: {len(todas)} linhas")


if __name__ == "__main__":
    main()
