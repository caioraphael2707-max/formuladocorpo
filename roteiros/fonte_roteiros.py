"""Fonte dos 10 primeiros roteiros, em formato de SÉRIE (Parte 1 + Parte 2).

Rode `python roteiros/fonte_roteiros.py` para gerar os JSON usados pelo pipeline.

Cada história tem 2 vídeos, ambos com MAIS DE 1 MINUTO (mesmo arquivo nas 3 redes):
  parte1 / parte2  -> TikTok (conta no Programa de Recompensas), YouTube Shorts e Instagram Reels
  (Shorts e Reels aceitam vídeos verticais de até 3 minutos)

Regras do formato:
  - Parte 1: gancho nos 2 primeiros segundos, história de verdade (não só enrolação), termina
    num suspense e pede para seguir o perfil.
  - Parte 2: começa com "Parte dois" + resumo de 1 frase (muita gente vê a Parte 2 primeiro),
    entrega o final com uma reviravolta.

Cada cena: (fala, tipo_de_cena, parâmetros, prompt de imagem em inglês para IA).
Parâmetros curtos: c=camera, e=efeito (i=impacto, w=whoosh).
"""
import json
from pathlib import Path

ESTILO = ("cinematic night scene, moody, deep blue and warm amber palette, silhouettes, film grain, "
          "vertical 9:16, no text, no watermark")
AVISO_IA = "🎙️ Narração e imagens geradas com IA."
CTA = "Segue o perfil pra ver a parte dois."
# Voz: Microsoft Azure (neural, pt-BR). Troque aqui depois de ouvir as amostras.
VOZ = "pt-BR-AntonioNeural"
PASTA = Path(__file__).parent

F, B, E, J, T = "farol", "barco", "escada", "janela", "tempestade"
ESP, CID, FLO, COR = "espaco", "cidade", "floresta", "corredor"


def cena(fala, tipo, params=None, prompt=""):
    p = dict(params or {})
    if "c" in p:
        p["camera"] = p.pop("c")
    if "e" in p:
        p["efeito"] = {"i": "impacto", "w": "whoosh"}[p.pop("e")]
    return {"fala": fala, "tipo": tipo, **p, "prompt_imagem": f"{prompt}, {ESTILO}" if prompt else ""}


ROTEIROS = []

# ============================================================ LINHA A: CONTOS
ROTEIROS.append(dict(
    id="01_farol", linha="A - Contos", humor="misterio",
    titulo="O farol que acende sozinho há 100 anos",
    gancho_desc="Ninguém mora lá. Não tem energia. Mesmo assim, ele acende toda noite. 🏝️",
    hashtags=["#conto", "#misterio", "#historias", "#ficcao", "#farol", "#arquivoimpossivel"],
    p1l=[
        cena("Esse farol acende sozinho há cem anos.", F, {"c": "aproxima"}, "lighthouse on rocky island with rotating beam"),
        cena("Não tem fio. Não tem gerador. Não tem ninguém.", F, {"perto": True, "c": "sobe", "e": "w"}, "close-up of glowing lighthouse lantern room"),
        cena("A prefeitura já cortou a energia três vezes. Na mesma noite, ele acendeu de novo.", F, {"c": "lateral"}, "lighthouse seen from the shore"),
        cena("Os pescadores da vila dizem que a luz não serve pra guiar os barcos.", B, {"pescador": False}, "fishing boats at night, lighthouse far away"),
        cena("Serve pra avisar.", F, {"neblina": True, "e": "i"}, "lighthouse beam cutting through fog"),
        cena("Em 1987, um pescador chamado Tião decidiu descobrir o segredo. Ele não acreditava em assombração.", B, {}, "fisherman in small boat at night"),
        cena("Remou até a ilha à meia-noite, com uma lanterna e muita coragem.", B, {"c": "aproxima"}, "fisherman rowing toward lighthouse, lantern"),
        cena("A porta do farol estava destrancada. Por dentro.", COR, {"e": "w"}, "inside old lighthouse, dim corridor"),
        cena("Trezentos degraus. Ele contou cada um.", E, {}, "looking up spiral staircase inside lighthouse"),
        cena("No meio da subida, ouviu passos descendo. Mas ninguém passou por ele.", E, {"c": "afasta"}, "dark spiral staircase, footsteps"),
        cena("Lá de cima vinha um cheiro de querosene. E de mar.", E, {"c": "aproxima"}, "light at the top of staircase"),
        cena("No topo, nenhuma lâmpada. Nenhum mecanismo. Só uma janela.", J, {"figura": False}, "arched window at top of lighthouse"),
        cena("A luz vinha do outro lado do vidro.", J, {"figura": False, "c": "aproxima"}, "light glowing behind foggy glass"),
        cena("E do outro lado do vidro, um homem segurava uma lanterna igual à dele.", J, {"e": "w"}, "man with oil lantern behind foggy window"),
        cena("Tião levantou a lanterna. O homem também.", J, {"foco": [0.55, 0.5]}, "two lanterns raised on both sides of glass"),
        cena("Tião deu um passo. O homem também.", J, {"foco": [0.5, 0.45]}, "two silhouettes facing each other through glass"),
        cena("Aí a luz bateu no rosto dele. E Tião reconheceu aquele rosto.", J, {"foco": [0.5, 0.42], "e": "i"}, "face hidden in lantern glare behind glass"),
        cena(CTA + " Ela chega amanhã.", J, {"foco": [0.5, 0.42], "c": "afasta"}, "silhouette behind foggy glass"),
    ],
    p2l=[
        cena("Parte dois. Do outro lado do vidro, no topo do farol, estava o próprio Tião.", J, {"c": "aproxima"}, "man with lantern behind foggy window"),
        cena("Mais velho. Cabelo branco. Uma cicatriz atravessando o rosto.", J, {"foco": [0.5, 0.42], "e": "i"}, "old fisherman face with scar"),
        cena("O velho não disse nada. Só apontou para o mar.", B, {"pescador": False}, "dark sea seen from lighthouse"),
        cena("E mexeu a boca, devagar, sem som.", J, {"foco": [0.5, 0.42]}, "old man's lips behind glass"),
        cena("Não saia amanhã.", J, {"foco": [0.5, 0.42], "e": "i"}, "old man's face, warning"),
        cena("Tião desceu os trezentos degraus correndo. Não olhou pra trás nenhuma vez.", E, {"c": "afasta", "e": "w"}, "running down spiral staircase"),
        cena("Ele nunca contou pra ninguém o que viu lá em cima.", F, {"c": "afasta"}, "lighthouse from the shore"),
        cena("No dia seguinte, o céu estava limpo. O mar, parado. Perfeito pra pescar.", B, {"pescador": False}, "calm sea, clear sky"),
        cena("Os amigos chamaram. A mulher dele estranhou. Mas Tião ficou em casa.", J, {"figura": False}, "house window facing the sea"),
        cena("Às seis da tarde, o vento virou.", T, {"c": "aproxima"}, "storm clouds forming over sea"),
        cena("Naquela noite, a tempestade levou todos os barcos da vila. Menos o dele.", T, {"e": "i"}, "violent storm, boats in giant waves"),
        cena("Os outros pescadores nunca voltaram. Nem os barcos.", B, {"pescador": False, "c": "afasta"}, "empty sea after storm"),
        cena("Desde então, ninguém na vila ri da luz do farol.", F, {}, "lighthouse beam at night"),
        cena("Hoje, Tião tem oitenta anos. É ele quem cuida do farol.", F, {"neblina": True}, "lighthouse in fog, old keeper"),
        cena("E tem uma cicatriz no rosto, de um acidente que aconteceu muitos anos depois.", J, {"foco": [0.5, 0.45]}, "old man with scar by window"),
        cena("Toda noite, ele sobe os trezentos degraus, acende a lanterna e olha pela janela.", E, {}, "spiral staircase, light at top"),
        cena("Esperando um jovem pescador.", B, {}, "young fisherman rowing at night"),
        cena("Porque ele sabe que, um dia, vai ter que estar do outro lado do vidro.", J, {"foco": [0.6, 0.55], "e": "i"}, "lantern glowing behind foggy window"),
    ],
))

ROTEIROS.append(dict(
    id="02_decimo_terceiro", linha="A - Contos", humor="terror",
    titulo="O prédio que não tem 13º andar",
    gancho_desc="O elevador sempre pulou do 12 pro 14. Até ontem. 🛗",
    hashtags=["#conto", "#terror", "#misterio", "#historiasdeterror", "#ficcao", "#arquivoimpossivel"],
    p1l=[
        cena("No prédio onde eu moro, não existe o décimo terceiro andar.", CID, {"c": "sobe"}, "tall apartment building at night"),
        cena("O elevador vai do doze direto pro catorze. O síndico diz que é superstição.", COR, {}, "old elevator hallway"),
        cena("Eu moro no catorze há seis anos. Nunca liguei pra isso.", CID, {"c": "lateral"}, "city skyline at night"),
        cena("Mas a minha vizinha, Dona Célia, sempre dizia: nunca pegue o elevador às três da manhã.", J, {}, "old woman silhouette at window"),
        cena("Ontem, eu cheguei do trabalho às três em ponto.", CID, {"c": "aproxima"}, "building entrance at 3am"),
        cena("E no painel do elevador, tinha um botão novo. Entre o doze e o catorze.", COR, {"e": "w"}, "elevator panel with glowing new button"),
        cena("Treze.", COR, {"e": "i", "c": "aproxima"}, "glowing elevator button 13"),
        cena("Eu apertei. Claro que apertei.", E, {}, "elevator shaft from below"),
        cena("O elevador subiu devagar. Muito mais devagar do que devia.", E, {"c": "afasta"}, "slow elevator shaft"),
        cena("A porta abriu num corredor igualzinho ao meu. Mesmo tapete. Mesma lâmpada piscando.", COR, {}, "identical apartment corridor"),
        cena("Mas o silêncio era diferente. Sem geladeira. Sem trânsito. Sem nada.", COR, {"pisca": False, "c": "aproxima"}, "silent empty corridor"),
        cena("Até o meu coração parecia bater mais baixo.", COR, {"pisca": False}, "silent corridor"),
        cena("Na porta do fundo, uma plaquinha com o meu nome.", COR, {"c": "aproxima"}, "apartment door with name plate"),
        cena("Debaixo da porta, uma luz acesa. E passos lá dentro.", COR, {"c": "aproxima"}, "light under a door"),
        cena("Passos que eu conhecia. Arrastando o chinelo, igual eu faço.", COR, {"c": "aproxima"}, "shadow of slippers under door"),
        cena("Eu bati.", COR, {"e": "w"}, "hand knocking on door"),
        cena("E alguém respondeu, lá de dentro, com a minha voz.", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "silhouette in bright doorway"),
        cena(CTA + " Amanhã eu conto o que aconteceu.", COR, {"pisca": False, "c": "afasta"}, "dark corridor"),
    ],
    p2l=[
        cena("Parte dois. No décimo terceiro andar, eu bati na porta do meu apartamento.", COR, {"c": "aproxima"}, "door at end of corridor"),
        cena("E alguém respondeu com a minha voz: já vai!", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "silhouette in bright doorway"),
        cena("Eu não esperei pra ver quem abria.", COR, {"pisca": False}, "empty corridor"),
        cena("Corri pro elevador e apertei o térreo umas vinte vezes.", E, {"e": "w"}, "elevator shaft, motion"),
        cena("Quando a porta abriu, o porteiro sorriu: boa noite, seu André.", COR, {"pisca": False}, "building lobby at night"),
        cena("Meu nome é Rafael.", CID, {"e": "i"}, "dark city skyline"),
        cena("Achei que ele tinha confundido. Subi pro catorze, pela escada.", E, {}, "stairwell from below"),
        cena("A chave serviu. A casa era a minha. Os móveis, os mesmos.", J, {"figura": False}, "apartment window at night"),
        cena("Mas tinha fotos na parede que eu nunca tirei. Eu, numa praia que nunca fui.", J, {"figura": False, "c": "aproxima"}, "unfamiliar photos on wall"),
        cena("Eu, de terno, num casamento.", J, {"figura": False, "c": "aproxima"}, "wedding photo on wall"),
        cena("Uma mulher saiu do quarto, me abraçou e disse: que bom que você voltou cedo, André.", J, {}, "woman silhouette by window"),
        cena("Eu não sou casado.", CID, {"uma_janela": True, "tudo_apagado": True, "e": "i"}, "dark city, single lit window"),
        cena("Desci correndo atrás do elevador. O botão do treze tinha sumido.", COR, {}, "elevator panel, missing button"),
        cena("E a Dona Célia, a vizinha, não existe nesse prédio.", J, {"figura": False}, "empty neighbor window"),
        cena("Faz um mês que eu moro aqui. Ela é gentil. Eu finjo que sou o André.", J, {}, "couple silhouette by window"),
        cena("Mas toda noite, às três da manhã, alguém bate na porta.", COR, {"c": "aproxima", "e": "w"}, "door at night, knocking"),
        cena("E pelo olho mágico, eu vejo o meu rosto. Desesperado. Querendo voltar pra casa.", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "face through peephole"),
    ],
))

ROTEIROS.append(dict(
    id="03_cidade_apagada", linha="A - Contos", humor="misterio",
    titulo="A cidade que apaga às 23h. Menos uma janela",
    gancho_desc="Todas as luzes apagam ao mesmo tempo. Só uma janela fica acesa. 🌃",
    hashtags=["#conto", "#misterio", "#suspense", "#historias", "#ficcao", "#arquivoimpossivel"],
    p1l=[
        cena("Nessa cidade, todas as luzes apagam às onze da noite. Todas, ao mesmo tempo.", CID, {"apagando": True}, "city lights going out at once"),
        cena("Não é lei. Não é falta de energia. Os técnicos já vieram três vezes.", CID, {"tudo_apagado": True, "c": "lateral"}, "dark city under stars"),
        cena("Você acende uma vela, ela apaga. Liga a lanterna do celular. Nada.", COR, {"pisca": False}, "dark hallway, faint light"),
        cena("As pessoas aprenderam a jantar cedo e dormir no escuro.", CID, {"tudo_apagado": True}, "sleeping dark city"),
        cena("Só uma janela fica acesa. No último andar do prédio mais alto.", CID, {"tudo_apagado": True, "uma_janela": True, "e": "w"}, "one lit window high up"),
        cena("E toda noite, a cortina se mexe.", CID, {"tudo_apagado": True, "uma_janela": True, "c": "aproxima"}, "curtain moving in lit window"),
        cena("Ninguém entra lá. A portaria diz que o apartamento está vazio desde 1979.", CID, {"tudo_apagado": True, "uma_janela": True}, "tall dark building, lit window"),
        cena("Eu cresci olhando pra aquela janela. Minha avó dizia pra nunca olhar por muito tempo.", J, {"figura": False}, "child's bedroom window at night"),
        cena("Ontem, eu decidi subir.", CID, {"tudo_apagado": True, "uma_janela": True, "c": "sobe"}, "looking up at tall building"),
        cena("O porteiro só me entregou uma lanterna. E disse: ela não vai funcionar.", COR, {"pisca": False}, "old doorman in dark lobby"),
        cena("Não funcionou.", COR, {"pisca": False, "e": "w"}, "dead flashlight in the dark"),
        cena("Vinte andares de escada, no escuro, tateando a parede.", E, {}, "dark stairwell from below"),
        cena("No décimo andar, ouvi alguém subindo atrás de mim.", E, {"c": "afasta"}, "dark stairwell, footsteps behind"),
        cena("Quando parei, os passos pararam também.", E, {}, "dark stairwell, silence"),
        cena("Quando voltei a subir, eles voltaram. Um degrau atrás.", E, {"c": "aproxima"}, "shadow one step behind on stairs"),
        cena("Lá em cima, no fim do corredor, a porta estava aberta. Como se alguém me esperasse.", COR, {"porta_aberta": True, "e": "i"}, "open door at end of dark corridor"),
        cena(CTA + " Amanhã eu conto o que tinha lá dentro.", COR, {"porta_aberta": True, "c": "aproxima"}, "open door, light inside"),
    ],
    p2l=[
        cena("Parte dois. Eu subi vinte andares no escuro até a única janela acesa da cidade.", CID, {"tudo_apagado": True, "uma_janela": True}, "one lit window in dark city"),
        cena("A porta estava aberta. Os passos atrás de mim tinham sumido.", COR, {"porta_aberta": True}, "open door at end of corridor"),
        cena("Lá dentro, nenhum móvel. Só uma cadeira virada pra janela. E um binóculo.", J, {"figura": False}, "empty room, chair facing window"),
        cena("No chão, centenas de folhas com anotações.", COR, {"estantes": True, "pisca": False}, "papers scattered on floor"),
        cena("Datas. Horários. E o meu endereço. Escrito com a minha letra.", COR, {"estantes": True, "pisca": False, "c": "aproxima", "e": "i"}, "handwritten address on paper"),
        cena("Eu sentei. Peguei o binóculo. Olhei pra cidade apagada lá embaixo.", CID, {"tudo_apagado": True, "c": "aproxima"}, "dark city through binoculars"),
        cena("Nada. Só escuro. Quilômetros de escuro.", CID, {"tudo_apagado": True, "c": "lateral"}, "endless dark city"),
        cena("Dava pra ouvir a cidade respirando, de tão quieta.", CID, {"tudo_apagado": True}, "silent dark city"),
        cena("Até que eu vi outra janela acesa. Pela primeira vez em quarenta anos.", CID, {"tudo_apagado": True, "uma_janela": True, "e": "w"}, "a single lit window far away"),
        cena("Era a minha. A janela do meu quarto.", J, {"figura": False, "c": "aproxima", "e": "i"}, "bedroom window lit at night"),
        cena("E tinha alguém lá dentro. Sentado numa cadeira. Olhando pra cá.", J, {"foco": [0.5, 0.45]}, "silhouette in window"),
        cena("Com um binóculo.", J, {"foco": [0.5, 0.42], "c": "aproxima"}, "silhouette holding binoculars"),
        cena("Eu levantei. Ele levantou. Eu acenei. Ele acenou. Mas ele fez antes de mim.", J, {"foco": [0.5, 0.45]}, "two silhouettes waving"),
        cena("Aí, atrás de mim, a porta se fechou sozinha.", COR, {"e": "i"}, "door slamming shut"),
        cena("E a luz da minha janela, lá embaixo, apagou.", CID, {"tudo_apagado": True}, "city completely dark"),
        cena("Hoje, a única janela acesa da cidade é esta.", CID, {"tudo_apagado": True, "uma_janela": True}, "one lit window high up"),
        cena("E toda noite, eu mexo a cortina. Esperando alguém ter coragem de subir.", J, {"foco": [0.5, 0.45], "e": "i"}, "silhouette moving curtain"),
    ],
))

ROTEIROS.append(dict(
    id="04_trilha", linha="A - Contos", humor="terror",
    titulo="A trilha onde a cachoeira está sempre a 2 km",
    gancho_desc="Cinco amigos. Uma trilha. A placa nunca muda. 🌲",
    hashtags=["#conto", "#terror", "#misterio", "#trilha", "#ficcao", "#arquivoimpossivel"],
    p1l=[
        cena("Cinco amigos entraram nessa trilha às quatro da tarde de um sábado.", FLO, {}, "forest trail at dusk"),
        cena("Ana, Pedro, Júlia, Caio e Lucas. Era pra ser um passeio de duas horas.", FLO, {"c": "lateral"}, "five friends hiking"),
        cena("A primeira placa dizia: cachoeira, dois quilômetros.", FLO, {"c": "aproxima"}, "wooden trail sign"),
        cena("Quarenta minutos depois, outra placa. Cachoeira, dois quilômetros.", FLO, {"c": "lateral", "e": "w"}, "identical trail sign"),
        cena("Eles riram. Deve ser erro da prefeitura.", FLO, {"c": "afasta"}, "friends laughing on trail"),
        cena("Mais uma hora. Outra placa. Dois quilômetros.", FLO, {"c": "aproxima"}, "same sign again, darker"),
        cena("Igualzinha. Com o mesmo risco de canivete no canto.", FLO, {"c": "aproxima"}, "knife scratch on wooden sign"),
        cena("Foi a Júlia quem fez aquele risco. Na primeira placa.", FLO, {"e": "i"}, "girl's hand scratching sign"),
        cena("O celular estava sem sinal. A bússola girava sem parar.", FLO, {"c": "lateral"}, "spinning compass"),
        cena("E o sol, que devia estar se pondo, estava parado no mesmo lugar do céu.", FLO, {"c": "sobe"}, "frozen sunset above forest"),
        cena("Resolveram voltar. Mas a trilha de volta também terminava numa placa.", FLO, {"e": "w"}, "trail sign at a fork"),
        cena("Cachoeira. Dois quilômetros.", FLO, {"c": "aproxima", "e": "i"}, "sign close-up, fog"),
        cena("Aí o sol, de repente, sumiu. Como se alguém tivesse apagado.", FLO, {}, "sudden darkness in forest"),
        cena("No escuro, eles viram uma luz entre as árvores. Uma fogueira.", FLO, {"luz": True}, "campfire glow between trees"),
        cena("Em volta, mochilas iguais às deles. A mesma barraca azul.", FLO, {"luz": True, "c": "aproxima"}, "campsite with blue tent"),
        cena("E cinco pessoas sentadas, de costas, em silêncio.", FLO, {"luz": True, "luz_x": 0.5}, "five silhouettes around campfire"),
        cena("Ninguém falava. Ninguém se mexia. Só o fogo estalava.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima"}, "crackling campfire"),
        cena("Quando eles chegaram perto, os cinco se viraram ao mesmo tempo.", FLO, {"luz": True, "luz_x": 0.5, "e": "i"}, "faces turning in firelight"),
        cena(CTA, FLO, {"luz": True, "luz_x": 0.5, "c": "afasta"}, "campfire in dark forest"),
    ],
    p2l=[
        cena("Parte dois. Cinco amigos perdidos numa trilha sem fim encontraram uma fogueira.", FLO, {"luz": True}, "campfire in forest"),
        cena("E cinco pessoas em volta dela se viraram ao mesmo tempo.", FLO, {"luz": True, "luz_x": 0.5}, "faces turning in firelight"),
        cena("Eram eles.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima", "e": "i"}, "faces in firelight"),
        cena("Mais magros. Com barba. Com as roupas rasgadas.", FLO, {"luz": True, "luz_x": 0.5}, "ragged hikers"),
        cena("A Júlia de lá olhou pra Júlia de cá e começou a chorar.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima"}, "two identical girls facing each other"),
        cena("Um deles disse: não adianta voltar. A gente já tentou. Faz três anos.", FLO, {"luz": True, "luz_x": 0.5}, "campfire, dark forest"),
        cena("A placa não muda. A trilha não termina. E a fogueira nunca apaga.", FLO, {"luz": True, "luz_x": 0.5, "c": "lateral"}, "endless trail"),
        cena("A gente já tentou de tudo. Correr. Dormir. Rezar.", FLO, {"luz": True, "luz_x": 0.5}, "exhausted hikers"),
        cena("Pedro perguntou: e a comida? A água?", FLO, {"luz": True, "luz_x": 0.5}, "hiker asking question"),
        cena("O outro Pedro só respondeu: você vai ver. A trilha cuida de tudo.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima", "e": "w"}, "ragged man smiling in firelight"),
        cena("Ninguém mais falou. Porque todo mundo tinha reparado na mesma coisa.", FLO, {"luz": True, "luz_x": 0.5, "c": "afasta"}, "campfire with empty seat"),
        cena("Em volta da fogueira, tinha seis lugares.", FLO, {"luz": True, "luz_x": 0.5, "e": "i"}, "six seats around campfire"),
        cena("E só cinco amigos tinham entrado na trilha.", FLO, {"luz": True, "luz_x": 0.5}, "empty sixth seat"),
        cena("O sexto lugar tinha uma mochila. Velha. Com um nome bordado.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima"}, "old backpack with embroidered name"),
        cena("Um nome que nenhum deles conhecia.", FLO, {"luz": True, "luz_x": 0.5}, "embroidered name close-up"),
        cena("Mas a mochila estava quente. Como se alguém tivesse acabado de levantar.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima"}, "warm empty seat"),
        cena("Aí, atrás deles, no escuro, alguém pisou num galho.", FLO, {"e": "w"}, "dark forest, something behind"),
        cena("E uma voz, bem calma, disse: finalmente, todo mundo chegou.", FLO, {"luz": True, "luz_x": 0.5, "e": "i"}, "figure emerging from dark forest"),
    ],
))

# ============================================================ LINHA B: E SE...?
ROTEIROS.append(dict(
    id="05_lua_sumisse", linha="B - E se...?", humor="scifi",
    titulo="E se a Lua sumisse hoje à noite?",
    gancho_desc="O que mudaria na Terra sem a Lua? 🌕",
    fontes="Fontes: NASA (Moon facts, Lunar Laser Ranging); Laskar et al. sobre a estabilidade do eixo terrestre.",
    hashtags=["#ese", "#curiosidades", "#ciencia", "#lua", "#astronomia", "#arquivoimpossivel"],
    p1l=[
        cena("E se a Lua sumisse hoje à noite?", ESP, {"lua": True, "c": "aproxima"}, "the Moon above Earth from space"),
        cena("Nada de explosão. Nada de pedaços caindo. Ela só some.", ESP, {"e": "w"}, "empty space where the Moon was"),
        cena("Quem estivesse olhando pro céu veria um buraco escuro no lugar dela.", FLO, {"c": "sobe"}, "night sky with missing moon"),
        cena("E as noites de lua cheia acabam. O céu fica escuro de verdade.", FLO, {}, "dark forest without moonlight"),
        cena("Em lugares sem iluminação, você mal veria a própria mão.", FLO, {"c": "aproxima"}, "hand in total darkness"),
        cena("Os eclipses também acabam. Para sempre.", ESP, {"sol": True, "horizonte": 0.62}, "Sun seen from space"),
        cena("O último eclipse da história já teria acontecido. E ninguém saberia qual foi.", ESP, {"sol": True, "horizonte": 0.65, "c": "afasta"}, "last solar eclipse"),
        cena("Agora, o mar.", B, {"pescador": False, "e": "w"}, "night sea"),
        cena("Muita gente acha que sem a Lua não teria mais maré. Não é bem assim.", B, {"pescador": False, "c": "lateral"}, "tide on a beach"),
        cena("O Sol também puxa a água. Então o mar continua subindo e descendo.", ESP, {"sol": True, "horizonte": 0.62}, "Sun pulling the oceans"),
        cena("Mas as marés ficam bem menores. Menos da metade do que são hoje.", B, {"pescador": False, "c": "afasta"}, "low tide harbor"),
        cena("Praias, mangues e portos inteiros mudariam.", B, {"pescador": False}, "mangrove at night"),
        cena("E muitos animais seriam afetados.", FLO, {}, "night animals"),
        cena("Corais que soltam ovos na lua cheia. Bichos que caçam ou se escondem guiados pela luz da noite.", FLO, {"c": "lateral"}, "coral spawning, owls at night"),
        cena("Tudo isso, em poucos dias.", ESP, {"noite_cidades": True}, "Earth at night"),
        cena("Mas o maior problema não aparece na primeira noite. Nem no primeiro ano.", ESP, {"horizonte": 0.6}, "Earth alone in space"),
        cena("Ele começa devagar. E muda o planeta inteiro.", ESP, {"horizonte": 0.55, "e": "i"}, "tilted Earth in space"),
        cena(CTA, ESP, {"horizonte": 0.6, "c": "afasta"}, "Earth in space"),
    ],
    p2l=[
        cena("Parte dois. Se a Lua sumisse hoje, o pior não seria a noite escura nem as marés menores.", ESP, {"lua": True}, "the Moon fading"),
        cena("Seria uma coisa que quase ninguém sabe. E que demora milhões de anos pra aparecer.", ESP, {"horizonte": 0.6, "e": "w"}, "Earth in space"),
        cena("A Terra é inclinada. É por isso que existem verão e inverno.", ESP, {"sol": True, "horizonte": 0.6}, "tilted Earth lit by Sun"),
        cena("E a Lua funciona como um peso que segura essa inclinação mais ou menos estável.", ESP, {"lua": True, "horizonte": 0.55}, "Earth and Moon, axis line"),
        cena("Sem ela, esse eixo poderia oscilar muito mais, ao longo de milhões de anos.", ESP, {"horizonte": 0.6, "c": "lateral"}, "wobbling Earth"),
        cena("E as estações iriam junto.", T, {}, "season chaos"),
        cena("Invernos mais extremos. Verões mais longos. Climas mudando de lugar.", T, {"c": "afasta"}, "extreme storm"),
        cena("Parece exagero? Olha pra Marte.", ESP, {"cor_planeta": [170, 80, 50], "horizonte": 0.6, "e": "w"}, "planet Mars in space"),
        cena("Marte não tem uma lua grande. E o eixo dele já balançou muito mais que o nosso.", ESP, {"cor_planeta": [170, 80, 50], "horizonte": 0.55, "c": "lateral"}, "Mars tilted"),
        cena("Os dias também mudariam. Hoje, a Lua freia a rotação da Terra bem devagarinho.", ESP, {"lua": True, "horizonte": 0.6}, "Earth rotating, Moon nearby"),
        cena("Sem ela, os dias continuariam crescendo, mas muito mais devagar.", ESP, {"horizonte": 0.6}, "Earth spinning"),
        cena("Mas o mais estranho é que a Lua já está indo embora.", ESP, {"lua": True, "e": "i"}, "the Moon drifting away"),
        cena("Ela se afasta da Terra quase quatro centímetros por ano.", ESP, {"lua": True, "c": "afasta"}, "the Moon far from Earth"),
        cena("Mais ou menos a velocidade em que a sua unha cresce.", ESP, {"lua": True}, "the Moon close-up"),
        cena("Os cientistas medem isso com laser, mirando espelhos que os astronautas deixaram lá.", ESP, {"lua": True, "c": "aproxima"}, "laser beam to the Moon"),
        cena("Sem pressa. Mas sem voltar.", ESP, {"lua": True, "planeta": False, "e": "i"}, "lonely Moon in dark space"),
    ],
))

ROTEIROS.append(dict(
    id="06_buraco_terra", linha="B - E se...?", humor="scifi",
    titulo="E se você pulasse num buraco que atravessa a Terra?",
    gancho_desc="De São Paulo até o outro lado do planeta em uns 40 minutos. 🌍",
    fontes="Fontes: cálculo do 'trem gravitacional' (Klotz, American Journal of Physics, 2015); poço superprofundo de Kola (12,2 km).",
    hashtags=["#ese", "#curiosidades", "#ciencia", "#fisica", "#terra", "#arquivoimpossivel"],
    p1l=[
        cena("E se você pulasse num buraco que atravessa a Terra inteira?", E, {}, "deep tunnel into the Earth"),
        cena("De São Paulo, você sairia no meio do Oceano Pacífico, ao sul do Japão.", ESP, {"horizonte": 0.55}, "Earth from space, Pacific Ocean"),
        cena("São quase treze mil quilômetros de queda.", E, {"c": "aproxima"}, "tunnel depth"),
        cena("Pra comparar: o buraco mais fundo que a humanidade já cavou tem só doze quilômetros.", CID, {}, "drilling tower at night"),
        cena("Levaram quase vinte anos pra chegar lá. E pararam porque a rocha estava quente demais.", CID, {"c": "aproxima"}, "abandoned drilling site"),
        cena("Mas vamos fingir que o calor e a pressão não existem.", E, {"e": "w"}, "tunnel into Earth"),
        cena("E, pra facilitar, vamos tirar o ar do buraco também.", E, {"c": "aproxima"}, "vacuum tunnel"),
        cena("Você pula.", E, {"e": "i"}, "person jumping into tunnel"),
        cena("No primeiro segundo, nada de especial. É como pular de um trampolim.", E, {"c": "aproxima"}, "falling"),
        cena("Mas você não para de acelerar.", E, {}, "falling faster"),
        cena("Em um minuto, você já está mais rápido que um avião.", E, {"c": "aproxima", "e": "w"}, "speed lines in tunnel"),
        cena("Em uns vinte minutos, passa de vinte e oito mil quilômetros por hora.", E, {}, "extreme speed"),
        cena("Mais rápido que qualquer bala já disparada.", E, {"c": "aproxima"}, "blur of speed"),
        cena("E aí você chega no centro da Terra.", ESP, {"sol": True, "planeta": False}, "glowing molten core"),
        cena("Um lugar quase tão quente quanto a superfície do Sol.", ESP, {"sol": True, "planeta": False, "c": "aproxima"}, "molten core glow"),
        cena("E lá acontece uma coisa estranha. Você flutua. Peso zero.", ESP, {"sol": True, "planeta": False, "e": "i"}, "floating figure in the core"),
        cena("Mas o mais estranho é o que acontece quando você chega do outro lado.", E, {"c": "afasta"}, "tunnel exit with sky light"),
        cena(CTA, E, {}, "tunnel"),
    ],
    p2l=[
        cena("Parte dois. Você pulou num buraco que atravessa a Terra, e passou pelo centro do planeta flutuando.", ESP, {"sol": True, "planeta": False}, "floating figure in glowing core"),
        cena("Agora começa a subida.", E, {"c": "afasta", "e": "w"}, "rising through tunnel"),
        cena("A mesma gravidade que te acelerou agora te freia.", E, {}, "tunnel"),
        cena("Você vai ficando cada vez mais devagar.", E, {"c": "afasta"}, "slowing in tunnel"),
        cena("Como uma bola jogada pra cima, perdendo força.", E, {}, "ball thrown upward"),
        cena("E uns quarenta minutos depois do pulo, chega do outro lado.", ESP, {"horizonte": 0.6}, "Earth, Pacific Ocean"),
        cena("Parado. No ar. Bem na boca do buraco. Por um instante.", ESP, {"horizonte": 0.6, "e": "i"}, "person at tunnel exit above ocean"),
        cena("Se alguém te segurar, você chegou. Do outro lado do mundo, sem gastar nada.", ESP, {"horizonte": 0.55}, "hand catching person at hole"),
        cena("Inclusive, tem cientistas que já calcularam trens que funcionariam assim.", CID, {}, "futuristic train tunnel"),
        cena("Sem motor, sem combustível. Só a gravidade.", E, {}, "gravity train tunnel"),
        cena("Mas se ninguém te segurar, você cai de novo.", E, {"e": "w"}, "falling again"),
        cena("E faz a viagem de volta. Mais quarenta minutos.", E, {"c": "aproxima"}, "tunnel"),
        cena("E vai e volta, pra sempre, como um pêndulo.", E, {}, "endless tunnel"),
        cena("São Paulo, Pacífico. São Paulo, Pacífico.", ESP, {"horizonte": 0.6, "c": "lateral"}, "Earth spinning"),
        cena("Só que, no mundo real, o buraco teria ar. E o ar ia te frear a cada viagem.", E, {"c": "afasta"}, "tunnel with air currents"),
        cena("Cada ida ficaria um pouco mais curta. Você não chegaria mais na boca do buraco.", E, {}, "tunnel"),
        cena("Até que, um dia, você pararia de vez. Sem tocar em nenhuma parede.", E, {"c": "aproxima"}, "tunnel center"),
        cena("Exatamente no centro da Terra. Flutuando. Pra sempre.", ESP, {"sol": True, "planeta": False, "e": "i"}, "figure floating still in glowing core"),
    ],
))

ROTEIROS.append(dict(
    id="07_sol_apagasse", linha="B - E se...?", humor="scifi",
    titulo="E se o Sol apagasse agora?",
    gancho_desc="Você levaria 8 minutos para perceber. ☀️",
    fontes="Fontes: NASA (tempo da luz Sol-Terra); estimativas de resfriamento publicadas por astrônomos em divulgação científica.",
    hashtags=["#ese", "#curiosidades", "#ciencia", "#sol", "#astronomia", "#arquivoimpossivel"],
    p1l=[
        cena("E se o Sol apagasse agora?", ESP, {"sol": True, "horizonte": 0.62, "c": "aproxima"}, "the Sun above Earth"),
        cena("Não explodisse. Só apagasse, como uma lâmpada.", ESP, {"sol": True, "horizonte": 0.62, "e": "w"}, "the Sun flickering"),
        cena("Durante oito minutos, você não perceberia nada.", CID, {}, "normal city"),
        cena("Porque a luz do Sol leva oito minutos pra chegar aqui.", ESP, {"sol": True, "horizonte": 0.62}, "sunlight traveling through space"),
        cena("O Sol que você vê no céu é sempre o Sol de oito minutos atrás.", ESP, {"sol": True, "horizonte": 0.65, "c": "afasta"}, "the Sun from Earth"),
        cena("E tem mais. A gravidade também viaja na velocidade da luz.", ESP, {"horizonte": 0.6}, "gravity waves in space"),
        cena("Então a Terra continuaria girando em volta do nada, por esses mesmos oito minutos.", ESP, {"horizonte": 0.55, "c": "lateral"}, "Earth orbiting empty space"),
        cena("Depois, seguiria em linha reta, pelo espaço.", ESP, {"horizonte": 0.6, "e": "w"}, "Earth drifting into darkness"),
        cena("E aí, de repente: escuro.", ESP, {"noite_cidades": True, "e": "i"}, "Earth in total darkness"),
        cena("Do lado do dia, o céu ficaria preto em um instante. Com estrelas ao meio-dia.", CID, {"c": "sobe"}, "stars at noon over city"),
        cena("A Lua apaga logo em seguida, porque ela só reflete a luz do Sol.", ESP, {"lua": True, "planeta": False}, "the Moon going dark"),
        cena("Mas Júpiter ainda brilharia por mais de uma hora. A luz que ele refletiu ainda estaria no caminho.", ESP, {"planeta": False}, "bright Jupiter in dark sky"),
        cena("Os satélites continuariam funcionando, até as baterias acabarem.", ESP, {"noite_cidades": True, "c": "lateral"}, "satellites orbiting dark Earth"),
        cena("As cidades ficariam acesas, enquanto houvesse energia.", CID, {}, "city lights in darkness"),
        cena("Nas primeiras horas, quase nada muda. O planeta ainda guarda o calor do dia.", CID, {"c": "aproxima"}, "city at night"),
        cena("Mas a contagem já começou.", CID, {"apagando": True}, "city lights going out"),
        cena("E o que vem depois é muito pior.", ESP, {"horizonte": 0.6, "e": "i"}, "dark Earth"),
        cena(CTA, ESP, {"horizonte": 0.6, "c": "afasta"}, "dark Earth in space"),
    ],
    p2l=[
        cena("Parte dois. O Sol apagou, e a Terra seguiu sozinha pelo espaço escuro.", ESP, {"horizonte": 0.6}, "dark Earth drifting"),
        cena("Agora começa o frio.", FLO, {"e": "w"}, "frost spreading"),
        cena("As plantas param de fazer fotossíntese na hora.", FLO, {}, "dark forest"),
        cena("Sem elas, a comida do planeta começa a acabar.", FLO, {"c": "lateral"}, "wilting forest"),
        cena("Em uma semana, a temperatura média cairia abaixo de quinze graus negativos.", FLO, {"c": "afasta"}, "frozen forest"),
        cena("Em um ano, uns setenta graus negativos.", T, {}, "ice storm"),
        cena("Mais frio que o inverno no meio da Antártida.", T, {"c": "aproxima"}, "frozen wasteland"),
        cena("O mar congelaria por cima. Mas o gelo funcionaria como um cobertor.", B, {"pescador": False}, "frozen sea surface"),
        cena("Lá no fundo, aquecida pelo calor do próprio planeta, a água continuaria líquida por muito tempo.", B, {"pescador": False, "c": "desce"}, "deep ocean under ice"),
        cena("Seria o último lugar quente do planeta.", B, {"pescador": False}, "warm deep ocean"),
        cena("E as pessoas?", CID, {"tudo_apagado": True, "e": "w"}, "dark city"),
        cena("Algumas poderiam resistir um tempo, perto de vulcões e fontes termais, como na Islândia.", F, {"neblina": True}, "geothermal steam at night"),
        cena("Ou em abrigos com energia nuclear. Mas por quanto tempo?", COR, {}, "underground shelter"),
        cena("O ar ficaria tão frio que, um dia, começaria a congelar e cair como neve.", T, {}, "frozen air falling like snow"),
        cena("Então, quem herdaria a Terra?", ESP, {"horizonte": 0.6}, "dark Earth"),
        cena("Não seríamos nós.", CID, {"apagando": True, "e": "i"}, "last city lights going out"),
        cena("Seriam micróbios no fundo do mar, perto de fontes de água quente.", ESP, {"horizonte": 0.6}, "hydrothermal vents"),
        cena("Eles vivem do calor que sai de dentro do planeta. Sem luz. Sem plantas. Sem nada.", ESP, {"horizonte": 0.65}, "deep sea microbes glowing"),
        cena("Nunca viram o Sol. E nunca precisaram dele.", ESP, {"horizonte": 0.7, "e": "i"}, "dark lonely Earth"),
    ],
))

# ============================================================ LINHA C: MUNDOS IMPOSSÍVEIS
ROTEIROS.append(dict(
    id="08_sombra_mentira", linha="C - Mundos impossíveis", humor="fantasia",
    titulo="A cidade onde a sua sombra denuncia suas mentiras",
    gancho_desc="Cada mentira, um passo. Quem mente muito fica sem sombra. 👤",
    hashtags=["#conto", "#fantasia", "#ficcao", "#mundoimaginario", "#historias", "#arquivoimpossivel"],
    p1l=[
        cena("Existe uma cidade onde ninguém consegue mentir.", CID, {"c": "sobe"}, "fantasy city at night"),
        cena("Não é lei. Não é castigo. É a luz. Ninguém sabe quando começou.", CID, {"c": "lateral"}, "city of lamps"),
        cena("Toda vez que alguém mente, a própria sombra dá um passo pra longe.", COR, {"pisca": False}, "shadow stepping away from person"),
        cena("Mentira pequena, um passinho. Mentira grande, ela vai embora de vez.", COR, {"porta_aberta": True, "e": "w"}, "shadow walking out a bright door"),
        cena("Por isso, lá, as ruas são cheias de lâmpadas. Todo mundo quer ver a sombra do outro.", CID, {}, "streets full of lamps"),
        cena("Os vendedores andam com a sombra coladinha no pé. É a melhor propaganda.", CID, {"c": "lateral"}, "market street, lanterns"),
        cena("Os políticos? Andam sempre na sombra dos outros.", CID, {"c": "aproxima"}, "people walking in others' shadows"),
        cena("Os médicos são os mais respeitados. Quando dizem que não vai doer, todo mundo olha pro chão.", COR, {"pisca": False}, "doctor and patient looking at shadows"),
        cena("Nos casamentos, ninguém diz sim. Os noivos só ficam parados, debaixo da luz.", J, {"figura": False}, "wedding under bright lamp"),
        cena("Se as duas sombras ficarem no lugar, todo mundo aplaude.", J, {"figura": False, "c": "aproxima"}, "two shadows side by side"),
        cena("E as crianças aprendem cedo: quem não tem sombra, não merece confiança.", J, {"figura": False}, "child at window"),
        cena("Lá, ninguém pergunta se você está bem. Olha pro seu pé.", CID, {"c": "aproxima"}, "people looking at feet"),
        cena("Mas tem uma coisa que ninguém conta pros turistas.", COR, {"e": "w"}, "dark alley"),
        cena("As sombras que vão embora não somem.", FLO, {"e": "i"}, "shadows gathering in darkness"),
        cena("Elas vão pra algum lugar. E guardam tudo o que ouviram.", FLO, {"c": "lateral"}, "dark district of shadows"),
        cena(CTA, FLO, {"c": "afasta"}, "dark district of shadows"),
    ],
    p2l=[
        cena("Parte dois. Na cidade onde a sombra foge de quem mente, as sombras que vão embora não somem.", CID, {}, "fantasy city at night"),
        cena("Elas se juntam num bairro escuro, no fim da cidade, onde nenhuma lâmpada funciona.", FLO, {}, "dark district"),
        cena("Ninguém mora lá. Mas o bairro está sempre cheio.", FLO, {"c": "lateral"}, "crowd of shadows"),
        cena("E à noite, quando todo mundo dorme, as sombras contam umas pras outras todas as mentiras que ouviram.", CID, {"tudo_apagado": True}, "dark sleeping city"),
        cena("Quem passa perto ouve sussurros. E às vezes reconhece a própria voz.", COR, {"pisca": False, "e": "w"}, "whispers in dark alley"),
        cena("Dizem que lá tem sombra de gente que mentiu uma vez só. E passou a vida inteira procurando por ela.", FLO, {"c": "lateral"}, "lonely shadow"),
        cena("Tem uma senhora que vai lá todo domingo, com uma lanterna.", FLO, {"luz": True}, "old woman with lantern in dark"),
        cena("Faz cinquenta anos que ela procura a sombra que perdeu no dia do casamento.", FLO, {"luz": True, "c": "aproxima"}, "old woman searching"),
        cena("Ninguém sabe qual foi a mentira. Ela nunca contou.", FLO, {"luz": True}, "lantern in the dark"),
        cena("Mas toda vez que ela passa, o bairro inteiro fica em silêncio.", FLO, {"luz": True, "c": "afasta", "e": "i"}, "shadows going silent"),
        cena("Eu nasci lá. Cresci com a sombra grudada no pé, de tanto medo de perder.", J, {"figura": False}, "child with long shadow"),
        cena("E por isso eu posso te dizer, com certeza:", J, {"foco": [0.5, 0.45]}, "silhouette by window"),
        cena("Essa história é verdadeira. Cada palavra. Eu juro.", J, {"foco": [0.5, 0.45], "c": "aproxima"}, "silhouette, lantern light"),
        cena("Pronto.", COR, {"pisca": False}, "corridor"),
        cena("Minha sombra acabou de ir embora.", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "shadow leaving through bright doorway"),
        cena("Se você ver ela por aí, fala que eu peço desculpa.", COR, {"porta_aberta": True}, "empty bright doorway"),
    ],
))

ROTEIROS.append(dict(
    id="09_biblioteca", linha="C - Mundos impossíveis", humor="fantasia",
    titulo="A biblioteca com um livro para cada vida",
    gancho_desc="Do primeiro choro à última palavra. Só existe uma regra. 📖",
    hashtags=["#conto", "#fantasia", "#ficcao", "#biblioteca", "#reflexao", "#arquivoimpossivel"],
    p1l=[
        cena("Existe uma biblioteca com um livro pra cada pessoa que já viveu.", COR, {"estantes": True, "pisca": False}, "endless library corridor"),
        cena("Cada livro conta uma vida inteira. Do primeiro choro até a última palavra.", COR, {"estantes": True, "pisca": False, "c": "aproxima"}, "books glowing on shelves"),
        cena("Ninguém sabe quem escreve.", E, {}, "spiral library staircase"),
        cena("Os corredores não têm fim. E só se entra uma vez na vida.", COR, {"estantes": True, "pisca": False, "c": "lateral"}, "endless corridors"),
        cena("Quem já entrou diz que o cheiro é de papel velho e chuva.", COR, {"estantes": True, "pisca": False}, "old library, rain"),
        cena("Uma mulher chamada Lúcia achou a entrada num sonho, depois do enterro do pai.", COR, {"estantes": True, "porta_aberta": True, "figura": True, "e": "w"}, "woman silhouette in doorway"),
        cena("Um bibliotecário muito velho apareceu do nada e disse uma única regra.", COR, {"estantes": True, "pisca": False}, "old librarian silhouette"),
        cena("Você pode ler a vida de qualquer pessoa. A sua, nunca.", COR, {"estantes": True, "pisca": False, "c": "aproxima", "e": "i"}, "librarian's warning"),
        cena("Lúcia procurou por horas. Até que achou: o livro do pai.", COR, {"estantes": True}, "searching shelves"),
        cena("Grosso. Gasto. Com uma mancha de café na capa, igual a todas as coisas dele.", J, {"figura": False}, "worn book with coffee stain"),
        cena("Ela foi direto pra última página.", J, {"figura": False, "c": "aproxima"}, "turning to last page"),
        cena("Ele morreu sozinho, de madrugada, num hospital. Ninguém nunca tinha contado como foi.", J, {"figura": False, "c": "afasta"}, "hospital window at night"),
        cena("A última coisa que ele disse, já sem forças, foi o nome dela.", J, {"figura": False, "c": "aproxima", "e": "i"}, "handwritten name on page"),
        cena("Ela chorou ali mesmo, no chão, por horas.", COR, {"estantes": True, "pisca": False}, "woman on library floor"),
        cena("Quando levantou, viu que a biblioteca estava vazia. O bibliotecário tinha sumido.", COR, {"estantes": True, "c": "afasta"}, "empty library"),
        cena("E ela não conseguiu resistir.", COR, {"estantes": True, "e": "w"}, "hand reaching for shelf"),
        cena("Ela quebrou a regra.", COR, {"estantes": True, "pisca": False, "e": "i"}, "forbidden book on table"),
        cena(CTA, COR, {"estantes": True, "pisca": False, "c": "afasta"}, "library corridor"),
    ],
    p2l=[
        cena("Parte dois. Na biblioteca com um livro pra cada vida, Lúcia quebrou a única regra.", COR, {"estantes": True, "pisca": False}, "endless library corridor"),
        cena("Ela foi procurar o próprio livro.", COR, {"estantes": True, "c": "lateral"}, "searching shelves"),
        cena("Não foi difícil. Ele estava sozinho numa mesa, no meio do corredor. Como se esperasse por ela.", COR, {"estantes": True, "pisca": False, "c": "aproxima"}, "single book on table"),
        cena("Estava aberto. E as letras apareciam sozinhas, enquanto ela vivia.", COR, {"estantes": True, "pisca": False, "e": "i"}, "book writing itself"),
        cena("Cada respiração. Cada pensamento. Tudo.", COR, {"estantes": True, "pisca": False, "c": "aproxima"}, "glowing letters"),
        cena("Ela leu a última frase escrita: Lúcia está lendo o próprio livro, e as mãos dela tremem.", J, {"foco": [0.6, 0.55]}, "trembling hands on book"),
        cena("As mãos dela tremeram. Exatamente como estava escrito.", J, {"foco": [0.6, 0.55], "c": "aproxima", "e": "w"}, "trembling hands"),
        cena("Ela voltou umas páginas. E leu coisas que nunca contou pra ninguém.", COR, {"estantes": True, "pisca": False}, "turning pages"),
        cena("Aí ela fez a pergunta que todo mundo faria: e o final?", E, {}, "spiral staircase of books"),
        cena("Ela correu pras últimas páginas. Quase tudo em branco.", E, {"c": "aproxima"}, "blank pages"),
        cena("Menos uma linha, escrita à mão, no meio de uma página vazia.", J, {"foco": [0.6, 0.55]}, "single line on blank page"),
        cena("Ela vai fechar este livro e viver diferente.", J, {"foco": [0.6, 0.55], "c": "aproxima", "e": "i"}, "handwritten sentence glowing"),
        cena("Lúcia fechou o livro. E acordou.", COR, {"estantes": True, "porta_aberta": True}, "library door opening to light"),
        cena("No travesseiro, um marcador de livro que não era dela.", J, {"figura": False}, "bookmark on pillow"),
        cena("Ela nunca soube o que estava escrito depois daquela linha.", J, {"figura": False, "c": "afasta"}, "morning window"),
        cena("Mas, naquele dia, ligou pra irmã com quem não falava fazia dez anos.", CID, {}, "phone call at dawn, city"),
        cena("E em algum lugar, numa biblioteca sem fim, a última linha mudou.", COR, {"estantes": True, "porta_aberta": True, "e": "i"}, "glowing book closing"),
    ],
))

ROTEIROS.append(dict(
    id="10_mar_devolve", linha="C - Mundos impossíveis", humor="fantasia",
    titulo="A praia onde o mar devolve tudo o que se perdeu",
    gancho_desc="Chaves, alianças, cartas. Um dia, o mar devolveu uma pessoa. 🌊",
    hashtags=["#conto", "#fantasia", "#ficcao", "#mar", "#emocionante", "#arquivoimpossivel"],
    p1l=[
        cena("Nessa praia, o mar devolve tudo o que alguém perdeu.", B, {"pescador": False}, "quiet moonlit beach"),
        cena("Chaves. Alianças. Cartas que nunca foram entregues.", B, {"pescador": False, "c": "aproxima"}, "lost objects on wet sand"),
        cena("Um menino perdeu o dente de leite na areia. Na manhã seguinte, estava de volta, embrulhado em alga.", B, {"pescador": False, "c": "lateral"}, "tiny tooth wrapped in seaweed"),
        cena("Uma senhora jogou fora as cartas de um ex-namorado. O mar devolveu, uma por uma, durante um mês.", B, {"pescador": False}, "letters washing ashore"),
        cena("Ninguém lá chora por coisa perdida. É só esperar a maré.", F, {"c": "afasta"}, "fishing village lighthouse"),
        cena("Mas o mar tem um preço: tudo volta exatamente como era no dia em que se perdeu.", F, {"neblina": True, "e": "w"}, "foggy sea"),
        cena("Uma flor volta fresca. Um relógio volta marcando a hora em que caiu.", B, {"pescador": False, "c": "aproxima"}, "old watch on sand"),
        cena("Até que, numa manhã de neblina, o mar devolveu um barco.", F, {"neblina": True, "apagado": True, "e": "w"}, "old boat emerging from fog"),
        cena("Pintado de azul. Com um nome que os mais velhos da vila reconheceram na hora.", B, {"pescador": False, "c": "aproxima"}, "blue boat with painted name"),
        cena("Dentro dele, um pescador desaparecido havia quarenta anos.", B, {"e": "i"}, "fisherman in boat, fog"),
        cena("Mesma roupa. Mesma idade. Molhado e confuso.", B, {"c": "aproxima"}, "young wet fisherman"),
        cena("Para ele, tinha sido só uma noite de tempestade.", T, {}, "storm at sea"),
        cena("Ele subiu a rua de casa, estranhando os carros, os postes, as antenas.", CID, {"c": "lateral"}, "modern street at night"),
        cena("Os vizinhos olhavam como se vissem um fantasma. Alguns faziam o sinal da cruz.", CID, {"c": "aproxima"}, "neighbors in windows"),
        cena("Ele parou na frente da casa dele. A mesma porta. Outra cor.", COR, {"pisca": False}, "small house door at night"),
        cena("E bateu.", COR, {"pisca": False, "c": "aproxima", "e": "i"}, "hand knocking on door"),
        cena(CTA, COR, {"pisca": False, "c": "aproxima"}, "closed door"),
    ],
    p2l=[
        cena("Parte dois. O mar devolveu um pescador desaparecido havia quarenta anos. Com a mesma idade do dia em que sumiu.", B, {}, "fisherman in boat, fog"),
        cena("Ele bateu na porta de casa.", COR, {"pisca": False}, "small house door"),
        cena("Uma mulher de cabelos grisalhos abriu.", COR, {"porta_aberta": True, "figura": True}, "grey-haired woman in doorway"),
        cena("Ele perguntou: a Dona Rosa está?", J, {}, "silhouette at window with lantern"),
        cena("Rosa era a esposa dele.", J, {"figura": False}, "old wedding photo"),
        cena("A mulher ficou um tempo calada. Olhou a roupa dele. As mãos. A aliança.", J, {"c": "aproxima"}, "woman looking at young man"),
        cena("Começou a chorar. E disse: pai?", J, {"foco": [0.5, 0.45], "e": "i"}, "emotional face lit by lantern"),
        cena("A menina de dez anos que ele deixou em casa agora tinha cinquenta.", J, {"figura": False}, "old photo of a little girl"),
        cena("Ela era mais velha que ele.", J, {"foco": [0.5, 0.45], "c": "aproxima"}, "older daughter, young father"),
        cena("Ele não sabia se abraçava ou se pedia desculpa.", J, {}, "hesitant embrace silhouette"),
        cena("Ele entrou. A casa tinha fotos dele na parede. Fotos de um homem que nunca envelheceu.", J, {"figura": False, "c": "lateral"}, "photos on wall"),
        cena("Ela fez café. Ele perguntou de novo pela Rosa.", J, {}, "kitchen window at night"),
        cena("A filha segurou a mão dele e contou.", J, {"c": "aproxima", "e": "w"}, "hands holding"),
        cena("A Dona Rosa esperou por ele a vida inteira. Toda manhã, na praia. Nunca casou de novo.", B, {"pescador": False, "c": "afasta"}, "woman alone on beach at dawn"),
        cena("E morreu há cinco anos.", F, {"neblina": True, "e": "i"}, "lighthouse in fog"),
        cena("Ele ficou em silêncio. Depois, levantou e foi até a janela. Olhou pro mar.", J, {"figura": False}, "window facing the sea"),
        cena("Desde aquele dia, os dois vão juntos à praia, toda manhã.", B, {"pescador": False, "c": "afasta"}, "two figures on beach at dawn"),
        cena("Porque o mar devolve tudo o que se perdeu.", B, {"pescador": False, "e": "i"}, "waves arriving at dawn"),
    ],
))


def post(r, parte):
    fontes = f"\n{r['fontes']}" if r.get("fontes") else ""
    ficcao = "" if r.get("fontes") else "\nConto de ficção do Arquivo Impossível."
    if parte == 1:
        chamada = "👉 Parte 2 amanhã, no mesmo horário. Siga o perfil pra não perder."
    else:
        chamada = "👈 Perdeu a Parte 1? Está no perfil (vídeo fixado)."
    return {
        "titulo": f"{r['titulo']} | Parte {parte}",
        "descricao": f"{r['gancho_desc']}\n{chamada}{ficcao}{fontes}\n{AVISO_IA}",
        "hashtags": r["hashtags"] + ["#parte" + str(parte)],
    }


def main():
    for r in ROTEIROS:
        dados = {
            "id": r["id"], "linha": r["linha"], "titulo": r["titulo"], "selo": "Arquivo Impossível",
            "voz": VOZ, "velocidade": 1.0, "humor": r["humor"],
            "post": {"parte1": post(r, 1), "parte2": post(r, 2)},
            "versoes": {
                "parte1": [{**c, "pausa": 0.3} for c in r["p1l"]],
                "parte2": [{**c, "pausa": 0.3} for c in r["p2l"]],
            },
        }
        caminho = PASTA / f"{r['id']}.json"
        caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
        pal = {k: sum(len(c["fala"].split()) for c in r[k]) for k in ("p1l", "p2l")}
        print(f"{caminho.name}: Parte 1 {pal['p1l']} · Parte 2 {pal['p2l']} palavras")


if __name__ == "__main__":
    main()
