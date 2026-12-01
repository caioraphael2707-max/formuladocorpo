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

# ordem das HISTÓRIAS. Cada história ocupa 2 dias: Parte 1 num dia, Parte 2 no dia seguinte, mesmo horário.
# Dias 1-14 (teste): 7 histórias alternando A/B/C. Dias 15-30: completam as roteirizadas e começam as ideias.
ORDEM = ["01", "05", "08", "02", "06", "09", "03", "07", "10", "04", "11", "18", "24", "12", "19"]


def carregar_roteiros():
    out = {}
    for p in ROTEIROS.glob("*.json"):
        r = json.loads(p.read_text(encoding="utf-8"))
        if "parte1" in r.get("post", {}):
            out[p.stem.split("_")[0]] = (p, r)
    return out


def linha_dia(i, inicio, num, parte, roteiros):
    dia = inicio + timedelta(days=i)
    if num in roteiros:
        p, r = roteiros[num]
        linha = r["linha"][0]
        post = r["post"][f"parte{parte}"]
        titulo = post["titulo"]
        desc_linhas = post["descricao"].splitlines()
        desc = desc_linhas[0]
        chamada = desc_linhas[1]
        status = f"pronto: saida/pacotes/{p.stem}/ (parte {parte})"
        gancho = r["versoes"][f"parte{parte}_curta"][0]["fala"]
    else:
        linha, tit, gancho_ideia, virada = IDEIAS[num]
        titulo = f"{tit} | Parte {parte}"
        desc = gancho_ideia if parte == 1 else "O final que ninguém espera."
        chamada = ("👉 Parte 2 amanhã, no mesmo horário. Siga o perfil pra não perder." if parte == 1
                   else "👈 Perdeu a Parte 1? Está no perfil (vídeo fixado).")
        gancho = gancho_ideia if parte == 1 else f"Parte dois. {gancho_ideia}"
        status = "ideia: pedir roteiro"
    aviso = AVISO_CIENCIA if linha == "B" else AVISO_FICCAO
    tags = " ".join(TAGS[linha] + [f"#parte{parte}"])
    fase = "teste (dias 1-14)" if i < 14 else "escala (reponderar no dia 15)"
    return {
        "dia": i + 1, "data": dia.isoformat(), "semana": DIAS_SEMANA[dia.weekday()], "fase": fase,
        "linha": linha, "caso": f"#{num}", "parte": parte, "status": status, "gancho_2s": gancho,
        "tiktok_18h30_parte_longa": f"{titulo}\n{desc} {chamada}\n{tags} #fyp",
        "reels_19h_parte_curta": f"{titulo} 👇\n{desc}\n{chamada}\n{aviso}\n{tags}",
        "shorts_19h30_titulo": f"{titulo} #shorts",
        "shorts_descricao": f"{desc}\n{chamada}\n{aviso}\n{tags} #shorts",
        "fixar_no_perfil": "fixar a Parte 1 desta história" if parte == 2 else "",
        "retencao_%": "", "compart+salv_por_1000": "", "seguidores_por_1000": "", "visitas_perfil": "",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inicio", default=None, help="data do dia 1 (AAAA-MM-DD). Padrão: próxima segunda.")
    a = ap.parse_args()
    hoje = date.today()
    inicio = date.fromisoformat(a.inicio) if a.inicio else hoje + timedelta(days=(7 - hoje.weekday()) % 7 or 7)
    roteiros = carregar_roteiros()
    linhas = []
    for k, num in enumerate(ORDEM):
        for parte in (1, 2):
            linhas.append(linha_dia(2 * k + parte - 1, inicio, num, parte, roteiros))

    extras = []
    for dia_n, vol in ((21, 1), (28, 2)):
        d = inicio + timedelta(days=dia_n - 1)
        extras.append({**{k: "" for k in linhas[0]}, "dia": dia_n, "data": d.isoformat(), "semana": DIAS_SEMANA[d.weekday()],
                       "fase": "vídeo longo (YouTube)", "linha": "mix", "caso": "compilação",
                       "status": f"python pipeline/compilar.py --todos --nome vol{vol}",
                       "gancho_2s": "Histórias completas, Parte 1 e 2 juntas",
                       "shorts_19h30_titulo": f"Histórias impossíveis completas para assistir no escuro | Arquivo Impossível Vol. {vol}",
                       "shorts_descricao": "As histórias inteiras (Parte 1 + Parte 2), sem pausa. Capítulos na descrição. 🎙️ Narração e imagens geradas com IA."})
    todas = sorted(linhas + extras, key=lambda x: (x["dia"], x["caso"] == "compilação"))

    with (PASTA / "calendario_30_dias.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(todas)

    md = ["# Calendário de 30 dias: Arquivo Impossível (formato Parte 1 / Parte 2)\n",
          f"Início: **{inicio.strftime('%d/%m/%Y')}** (segunda). Cada história ocupa 2 dias: **Parte 1** num dia, "
          "**Parte 2** no dia seguinte, no mesmo horário. Assim quem gostou da Parte 1 tem um motivo para seguir o perfil "
          "e voltar no dia seguinte.\n",
          "Horários de Brasília: TikTok 18h30 (versão longa, acima de 1 min), Reels 19h e Shorts 19h30 (versão curta). "
          "Ajuste os horários depois de 2 semanas, pelo painel de \"quando seus seguidores estão online\".\n",
          "Linhas: **A** = Contos · **B** = E se...? · **C** = Mundos impossíveis. "
          "Planilha completa, com legendas por plataforma e colunas de métricas: `calendario_30_dias.csv`.\n",
          "| Dia | Data | Linha | Caso | Parte | Título | Primeira frase | Status |", "|---|---|---|---|---|---|---|---|"]
    for x in todas:
        titulo = x["shorts_19h30_titulo"].replace(" #shorts", "").replace(" | ", " · ")
        md.append(f"| {x['dia']} | {x['data'][8:]}/{x['data'][5:7]} ({x['semana']}) | {x['linha']} | {x['caso']} | "
                  f"{x['parte']} | {titulo} | {x['gancho_2s']} | {x['status']} |")
    md.append("\n## Rotina de cada par de dias\n")
    md.append("- **Dia da Parte 1:** postar nas 3 redes. Responder comentários com \"amanhã sai a parte 2 👀\".")
    md.append("- **Dia da Parte 2:** postar nas 3 redes; **fixar a Parte 1 no topo do perfil** (TikTok e Instagram permitem fixar até 3 vídeos); "
              "no YouTube, ligar a Parte 2 à Parte 1 pelo campo \"Vídeo relacionado\" (se aparecer); "
              "no TikTok, colocar as duas partes na mesma playlist (se a conta tiver a opção).")
    md.append("- Na planilha, compare **visitas ao perfil** e **seguidores por 1.000 views** da Parte 1: é o que mostra se o formato está funcionando.")
    md.append("\n## Hashtags por linha\n")
    for k, v in TAGS.items():
        md.append(f"- **{k}:** {' '.join(v)} + #parte1 ou #parte2")
    md.append("\nUse de 3 a 6 hashtags principais. Mais do que isso não ajuda. Some 1 ou 2 específicas do tema (ex.: #farol, #lua).")
    md.append("\n## Ideias novas (roteiros a escrever, também em 2 partes)\n")
    for num, (lin, tit, gan, vir) in IDEIAS.items():
        usada = " *(no calendário)*" if num in ORDEM else ""
        md.append(f"- **#{num} ({lin}) {tit}.**{usada} Gancho: \"{gan}\" Virada: {vir}")
    (PASTA / "calendario_30_dias.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"calendário gerado a partir de {inicio}: {len(todas)} linhas")


if __name__ == "__main__":
    main()
