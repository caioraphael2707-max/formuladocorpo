"""Fonte dos 10 primeiros roteiros. Rode `python roteiros/fonte_roteiros.py` para gerar os JSON.

Cada cena: (fala, tipo_de_cena, parâmetros, prompt de imagem em inglês para IA).
Parâmetros curtos: c=camera, e=efeito. O estilo visual fixo do canal é somado ao prompt.
"""
import json
from pathlib import Path

ESTILO = ("cinematic night scene, moody, deep blue and warm amber palette, silhouettes, film grain, "
          "vertical 9:16, no text, no watermark")
AVISO_IA = "🎙️ Narração e imagens geradas com IA."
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

# ============================================================ LINHA A: CONTOS DE 30 SEGUNDOS
ROTEIROS.append(dict(
    id="01_farol", linha="A - Contos", humor="misterio",
    titulo="O farol que acende sozinho há 100 anos",
    descricao="Ninguém mora lá. Não tem energia. Mesmo assim, ele acende toda noite. 🏝️\nConto de ficção do Arquivo Impossível.",
    hashtags=["#conto", "#misterio", "#historias", "#ficcao", "#farol", "#arquivoimpossivel"],
    curta=[
        cena("Esse farol acende sozinho há cem anos.", F, {"c": "aproxima"}, "lighthouse on rocky island with rotating beam"),
        cena("Não tem fio. Não tem gerador. Não tem ninguém.", F, {"perto": True, "c": "sobe", "e": "w"}, "close-up of glowing lighthouse lantern room, empty"),
        cena("Em 1987, um pescador subiu para descobrir o segredo.", B, {}, "lone fisherman in small boat, distant lighthouse"),
        cena("Trezentos degraus.", E, {"e": "w"}, "looking up a spiral stone staircase, light at the top"),
        cena("No topo, nenhuma lâmpada. Só uma janela.", J, {"figura": False}, "arched window at top of lighthouse, foggy glass"),
        cena("Do outro lado do vidro, um homem segurava uma lanterna.", J, {"e": "w"}, "silhouette of man holding oil lantern behind foggy window"),
        cena("Era ele mesmo. Mais velho.", J, {"foco": [0.5, 0.42], "e": "i"}, "old fisherman face lit by lantern behind glass"),
        cena("O velho apontou para o mar e disse: não saia hoje.", B, {"pescador": False, "c": "afasta"}, "empty boat at small dock, ominous calm sea"),
        cena("Naquela noite, a tempestade levou todos os barcos. Menos o dele.", T, {"e": "i"}, "violent storm at sea, lightning, small boats in waves"),
        cena("Hoje, é ele quem acende o farol.", F, {"neblina": True, "c": "afasta"}, "lighthouse beam in light fog"),
        cena("E sabe que um dia vai estar do outro lado do vidro.", J, {"foco": [0.6, 0.55]}, "lantern glowing behind foggy arched window"),
    ],
    longa=[
        cena("Esse farol acende sozinho há cem anos.", F, {"c": "aproxima"}, "lighthouse on rocky island with rotating beam"),
        cena("Não tem fio. Não tem gerador. Não tem ninguém.", F, {"perto": True, "c": "sobe", "e": "w"}, "close-up of glowing lighthouse lantern room"),
        cena("A prefeitura já cortou a energia três vezes. Na mesma noite, ele acendeu de novo.", F, {"c": "lateral"}, "lighthouse seen from the shore at night"),
        cena("Em 1987, um pescador chamado Tião decidiu descobrir o segredo.", B, {}, "fisherman in small boat at night"),
        cena("Ele remou até a ilha à meia-noite, com uma lanterna e muita coragem.", B, {"c": "aproxima"}, "fisherman rowing toward lighthouse island, lantern"),
        cena("A porta do farol estava destrancada. Por dentro.", COR, {"e": "w"}, "inside old lighthouse, dim corridor, door at the end"),
        cena("Trezentos degraus. Ele contou cada um.", E, {}, "looking up spiral staircase inside lighthouse"),
        cena("No meio da subida, ouviu passos descendo. Mas ninguém passou por ele.", E, {"c": "afasta"}, "dark spiral staircase, footsteps"),
        cena("No topo, nenhuma lâmpada. Só uma janela.", J, {"figura": False}, "arched window at top of lighthouse"),
        cena("E do outro lado do vidro, um homem segurava uma lanterna igual à dele.", J, {"e": "w"}, "man with oil lantern behind foggy window"),
        cena("Tião chegou mais perto. O homem também.", J, {"foco": [0.5, 0.45]}, "two silhouettes facing each other through glass"),
        cena("Era ele mesmo. Mais velho. Com uma cicatriz no rosto.", J, {"foco": [0.5, 0.42], "e": "i"}, "old fisherman face with scar lit by lantern"),
        cena("O velho apontou para o mar e mexeu a boca, sem som: não saia amanhã.", B, {"pescador": False, "c": "afasta"}, "empty boat at dock, ominous calm sea"),
        cena("Tião desceu correndo. E no dia seguinte, ficou em casa.", F, {"c": "afasta"}, "lighthouse at dawn, calm"),
        cena("Naquela noite, a tempestade levou todos os barcos da vila. Menos o dele.", T, {"e": "i"}, "violent storm at sea, lightning, boats in giant waves"),
        cena("Hoje, Tião tem oitenta anos. É ele quem cuida do farol.", F, {"neblina": True}, "lighthouse in fog, old keeper"),
        cena("Toda noite, ele sobe os trezentos degraus e olha pela janela.", E, {}, "spiral staircase, warm light at the top"),
        cena("Esperando um jovem pescador com uma lanterna na mão.", J, {"foco": [0.6, 0.55]}, "lantern glowing behind foggy arched window"),
    ],
))

ROTEIROS.append(dict(
    id="02_decimo_terceiro", linha="A - Contos", humor="terror",
    titulo="O prédio que não tem 13º andar",
    descricao="O elevador sempre pulou do 12 pro 14. Até ontem. 🛗\nConto de ficção do Arquivo Impossível.",
    hashtags=["#conto", "#terror", "#misterio", "#historiasdeterror", "#ficcao", "#arquivoimpossivel"],
    curta=[
        cena("No prédio onde eu moro, não existe o décimo terceiro andar.", CID, {"c": "sobe"}, "tall apartment building at night"),
        cena("Do doze, o elevador pula direto pro catorze.", COR, {}, "old elevator hallway, flickering light"),
        cena("Até ontem. Quando apareceu um botão novo.", COR, {"e": "w"}, "elevator panel with a glowing new button"),
        cena("Treze.", COR, {"e": "i", "c": "aproxima"}, "glowing elevator button number 13"),
        cena("Eu apertei. Claro que apertei.", E, {}, "elevator shaft seen from below"),
        cena("A porta abriu num corredor igual ao meu. Mesmo tapete. Mesmas portas.", COR, {"pisca": False}, "identical apartment corridor, eerie silence"),
        cena("Na porta do meu apartamento, uma luz acesa lá dentro.", COR, {"c": "aproxima"}, "light under apartment door at end of corridor"),
        cena("Eu bati. Alguém respondeu, com a minha voz: já vai!", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "door opening, silhouette in bright doorway"),
        cena("Voltei correndo pro elevador e desci.", E, {"e": "w"}, "spiral stairwell seen from below"),
        cena("Em casa, uma mulher me abraçou e disse: que bom que você voltou cedo.", J, {}, "silhouette by window, warm lamp light"),
        cena("Eu não sou casado.", CID, {"uma_janela": True, "tudo_apagado": True, "e": "i"}, "dark city, a single lit window"),
    ],
    longa=[
        cena("No prédio onde eu moro, não existe o décimo terceiro andar.", CID, {"c": "sobe"}, "tall apartment building at night"),
        cena("O elevador vai do doze direto pro catorze. O síndico diz que é superstição.", COR, {}, "old elevator hallway"),
        cena("Eu moro no catorze há seis anos. Nunca liguei pra isso.", CID, {"c": "lateral"}, "city skyline at night"),
        cena("Até ontem, às três da manhã, quando apareceu um botão novo no painel.", COR, {"e": "w"}, "elevator panel with a glowing new button"),
        cena("Treze.", COR, {"e": "i", "c": "aproxima"}, "glowing elevator button 13"),
        cena("Eu apertei. Claro que apertei.", E, {}, "elevator shaft seen from below"),
        cena("O elevador subiu devagar. Muito mais devagar do que devia.", E, {"c": "afasta"}, "slow elevator shaft"),
        cena("A porta abriu num corredor igualzinho ao meu. Mesmo tapete. Mesma lâmpada piscando.", COR, {}, "identical apartment corridor"),
        cena("Mas o silêncio era diferente. Sem geladeira. Sem trânsito. Sem nada.", COR, {"pisca": False, "c": "aproxima"}, "silent empty corridor"),
        cena("Na porta do fundo, uma plaquinha com o meu nome.", COR, {"c": "aproxima"}, "apartment door with name plate"),
        cena("Debaixo da porta, uma luz acesa. E passos lá dentro.", COR, {"c": "aproxima"}, "light under a door, shadow of footsteps"),
        cena("Eu bati. Alguém respondeu, com a minha voz: já vai!", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "door opening, silhouette in bright doorway"),
        cena("Eu corri pro elevador e apertei o térreo umas vinte vezes.", E, {"e": "w"}, "spiral stairwell, motion"),
        cena("Quando a porta abriu, o porteiro sorriu: boa noite, seu André.", COR, {"pisca": False}, "building lobby at night"),
        cena("Meu nome é Rafael.", CID, {"e": "i"}, "dark city skyline"),
        cena("Subi pro catorze. A chave serviu. A casa era a minha, mas tinha fotos que eu nunca tirei.", J, {"figura": False}, "apartment window at night, unfamiliar photos"),
        cena("Uma mulher saiu do quarto, me abraçou e disse: que bom que você voltou cedo.", J, {}, "woman silhouette by window, warm lamp light"),
        cena("Eu não sou casado.", CID, {"uma_janela": True, "tudo_apagado": True, "e": "i"}, "dark city, single lit window"),
        cena("E desde ontem, o botão do treze sumiu de novo.", COR, {}, "elevator panel, missing button"),
    ],
))

ROTEIROS.append(dict(
    id="03_cidade_apagada", linha="A - Contos", humor="misterio",
    titulo="A cidade que apaga às 23h. Menos uma janela",
    descricao="Todas as luzes apagam ao mesmo tempo. Só uma janela fica acesa. 🌃\nConto de ficção do Arquivo Impossível.",
    hashtags=["#conto", "#misterio", "#suspense", "#historias", "#ficcao", "#arquivoimpossivel"],
    curta=[
        cena("Nessa cidade, todas as luzes apagam às onze da noite. Todas.", CID, {"apagando": True}, "city skyline lights going out at once"),
        cena("Não é lei. Não é falta de energia. Ninguém sabe por quê.", CID, {"tudo_apagado": True, "c": "lateral"}, "pitch-dark city under stars"),
        cena("Só uma janela continua acesa. No prédio mais alto.", CID, {"tudo_apagado": True, "uma_janela": True, "e": "w"}, "dark city with one lit window high up"),
        cena("Ninguém mora lá desde 1979. Ontem, eu subi.", E, {"e": "w"}, "dark stairwell seen from below"),
        cena("Vinte andares. A porta estava aberta.", COR, {"porta_aberta": True}, "open door at end of dark corridor, light inside"),
        cena("Como se alguém me esperasse.", COR, {"porta_aberta": True, "c": "aproxima"}, "open door, light inside"),
        cena("Lá dentro, só uma cadeira, virada pra janela. E um binóculo.", J, {"figura": False}, "empty room, chair facing window, binoculars"),
        cena("Eu olhei pelo binóculo, pra cidade escura lá embaixo.", CID, {"tudo_apagado": True, "c": "aproxima"}, "dark city seen through binoculars"),
        cena("E vi a única outra janela acesa.", CID, {"tudo_apagado": True, "uma_janela": True, "c": "aproxima", "e": "i"}, "a single lit window far away"),
        cena("Era a minha. E tinha alguém lá dentro, olhando pra cá.", J, {"foco": [0.5, 0.45], "e": "i"}, "silhouette in window holding binoculars"),
    ],
    longa=[
        cena("Nessa cidade, todas as luzes apagam às onze da noite. Todas, ao mesmo tempo.", CID, {"apagando": True}, "city lights going out at once"),
        cena("Não é lei. Não é falta de energia. Os técnicos já vieram três vezes.", CID, {"tudo_apagado": True, "c": "lateral"}, "dark city under stars"),
        cena("Você acende uma vela, ela apaga. Liga a lanterna do celular. Nada.", COR, {"pisca": False}, "dark hallway, faint light"),
        cena("Só uma janela fica acesa. No último andar do prédio mais alto.", CID, {"tudo_apagado": True, "uma_janela": True, "e": "w"}, "one lit window high up in dark city"),
        cena("E toda noite, a cortina se mexe.", CID, {"tudo_apagado": True, "uma_janela": True, "c": "aproxima"}, "curtain moving in lit window"),
        cena("Ninguém entra lá. A portaria diz que o apartamento está vazio desde 1979.", CID, {"tudo_apagado": True, "uma_janela": True, "c": "aproxima"}, "tall dark building, lit window"),
        cena("Eu cresci olhando pra aquela janela. E ontem, decidi subir.", J, {"figura": False}, "child's bedroom window at night"),
        cena("Vinte andares de escada, no escuro.", E, {"e": "w"}, "dark stairwell from below"),
        cena("No décimo andar, ouvi alguém subindo atrás de mim. Quando parei, os passos pararam também.", E, {"c": "afasta"}, "dark stairwell, footsteps behind"),
        cena("A porta estava aberta. Como se alguém me esperasse.", COR, {"porta_aberta": True}, "open door at end of dark corridor"),
        cena("Lá dentro, nenhum móvel. Só uma cadeira virada pra janela. E um binóculo.", J, {"figura": False, "c": "aproxima"}, "empty room, chair facing window"),
        cena("No chão, centenas de folhas. Datas, horários. E o meu endereço.", COR, {"estantes": True, "pisca": False}, "papers scattered on floor, notes"),
        cena("Eu sentei. Peguei o binóculo. Olhei pra cidade apagada lá embaixo.", CID, {"tudo_apagado": True, "c": "aproxima"}, "dark city through binoculars"),
        cena("E vi outra janela acesa. Pela primeira vez em quarenta anos.", CID, {"tudo_apagado": True, "uma_janela": True, "e": "i"}, "a single lit window far away"),
        cena("Era a minha. A janela do meu quarto.", J, {"figura": False, "c": "aproxima"}, "bedroom window lit at night"),
        cena("E tinha alguém lá dentro. Sentado numa cadeira. Olhando pra cá. Com um binóculo.", J, {"foco": [0.5, 0.45], "e": "i"}, "silhouette in window holding binoculars"),
    ],
))

ROTEIROS.append(dict(
    id="04_trilha", linha="A - Contos", humor="terror",
    titulo="A trilha onde a cachoeira está sempre a 2 km",
    descricao="Cinco amigos. Uma trilha. A placa nunca muda. 🌲\nConto de ficção do Arquivo Impossível.",
    hashtags=["#conto", "#terror", "#misterio", "#trilha", "#ficcao", "#arquivoimpossivel"],
    curta=[
        cena("Cinco amigos entraram nessa trilha às quatro da tarde.", FLO, {}, "forest trail at dusk"),
        cena("A placa dizia: cachoeira, dois quilômetros.", FLO, {"c": "aproxima"}, "wooden trail sign in forest"),
        cena("Uma hora depois, outra placa. Cachoeira, dois quilômetros.", FLO, {"c": "lateral", "e": "w"}, "identical trail sign, darker forest"),
        cena("Depois outra. E outra. Sempre dois quilômetros.", FLO, {"c": "afasta"}, "endless forest trail"),
        cena("Escureceu. Eles viram uma fogueira entre as árvores.", FLO, {"luz": True}, "campfire glowing between pine trees"),
        cena("Mochilas iguais às deles. A mesma barraca azul.", FLO, {"luz": True, "c": "aproxima"}, "campsite with blue tent and backpacks"),
        cena("E cinco pessoas sentadas em volta do fogo, de costas.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima"}, "five silhouettes around a campfire, backs turned"),
        cena("Quando eles chegaram perto, os cinco se viraram ao mesmo tempo.", FLO, {"luz": True, "luz_x": 0.5, "e": "i"}, "five faces turning in firelight"),
        cena("Eram eles. Magros. Cansados.", FLO, {"luz": True, "luz_x": 0.5}, "exhausted hikers in firelight"),
        cena("Um deles disse: não adianta voltar. A gente já tentou. Faz três anos.", FLO, {"luz": True, "luz_x": 0.5, "e": "i", "c": "afasta"}, "campfire in dark forest, fog"),
    ],
    longa=[
        cena("Cinco amigos entraram nessa trilha às quatro da tarde de um sábado.", FLO, {}, "forest trail at dusk"),
        cena("A primeira placa dizia: cachoeira, dois quilômetros.", FLO, {"c": "aproxima"}, "wooden trail sign"),
        cena("Quarenta minutos depois, outra placa. Cachoeira, dois quilômetros.", FLO, {"c": "lateral", "e": "w"}, "identical trail sign"),
        cena("Eles riram. Deve ser erro da prefeitura.", FLO, {"c": "afasta"}, "friends on forest trail"),
        cena("Mais uma hora. Outra placa. Dois quilômetros.", FLO, {"c": "aproxima"}, "same sign again, darker"),
        cena("Igualzinha. Com o mesmo risco de canivete no canto.", FLO, {"c": "aproxima"}, "knife scratch on wooden sign"),
        cena("O celular estava sem sinal. A bússola girava sem parar.", FLO, {"c": "lateral"}, "spinning compass in hand, forest"),
        cena("E o sol, que devia estar se pondo, estava parado no mesmo lugar do céu.", FLO, {"c": "sobe"}, "frozen sunset above forest"),
        cena("Resolveram voltar. Mas a trilha de volta também terminava numa placa.", FLO, {"e": "w"}, "trail sign at a fork"),
        cena("Cachoeira. Dois quilômetros.", FLO, {"c": "aproxima", "e": "i"}, "sign close-up, fog"),
        cena("Escureceu. Foi aí que eles viram uma luz entre as árvores. Uma fogueira.", FLO, {"luz": True}, "campfire glow between trees"),
        cena("Em volta, mochilas iguais às deles. A mesma barraca azul.", FLO, {"luz": True, "c": "aproxima"}, "campsite with blue tent"),
        cena("E cinco pessoas sentadas, de costas, em silêncio.", FLO, {"luz": True, "luz_x": 0.5}, "five silhouettes around campfire"),
        cena("Quando eles chegaram perto, os cinco se viraram ao mesmo tempo.", FLO, {"luz": True, "luz_x": 0.5, "e": "i"}, "faces turning in firelight"),
        cena("Eram eles. Mais magros. Com barba. Com as roupas rasgadas.", FLO, {"luz": True, "luz_x": 0.5, "c": "aproxima"}, "ragged hikers in firelight"),
        cena("Um deles disse: não adianta voltar. A gente já tentou. Faz três anos.", FLO, {"luz": True, "luz_x": 0.5}, "campfire, dark forest"),
        cena("Ninguém respondeu. Porque todo mundo tinha reparado na mesma coisa.", FLO, {"luz": True, "luz_x": 0.5, "c": "afasta"}, "campfire with empty seat"),
        cena("Em volta da fogueira, tinha seis lugares.", FLO, {"luz": True, "luz_x": 0.5, "e": "i"}, "six seats around campfire, one empty"),
    ],
))

# ============================================================ LINHA B: E SE...?
ROTEIROS.append(dict(
    id="05_lua_sumisse", linha="B - E se...?", humor="scifi",
    titulo="E se a Lua sumisse hoje à noite?",
    descricao=("O que mudaria na Terra sem a Lua? 🌕\n"
               "Fontes: NASA (Moon facts, lunar laser ranging); estudos de Laskar et al. sobre a estabilidade do eixo terrestre."),
    hashtags=["#ese", "#curiosidades", "#ciencia", "#lua", "#astronomia", "#arquivoimpossivel"],
    curta=[
        cena("E se a Lua sumisse hoje à noite?", ESP, {"lua": True, "c": "aproxima"}, "the Moon above Earth seen from space"),
        cena("Primeiro, a noite ficaria muito mais escura. Escura de verdade.", ESP, {"noite_cidades": True, "e": "w"}, "Earth at night from space, no moon"),
        cena("As marés não acabariam, porque o Sol também puxa o mar. Mas ficariam bem menores.", B, {"pescador": False}, "calm sea at night, low tide"),
        cena("Corais e muitos animais que se guiam pela Lua ficariam perdidos.", B, {"pescador": False, "c": "afasta"}, "coral reef at night, moonlight"),
        cena("E o pior viria devagar. Sem a Lua, a inclinação da Terra poderia começar a oscilar.", ESP, {"horizonte": 0.55}, "tilted Earth in space"),
        cena("Em milhões de anos, isso bagunçaria as estações.", T, {}, "extreme storm, chaotic climate"),
        cena("Mas o mais estranho é que a Lua já está indo embora.", ESP, {"lua": True, "e": "i"}, "the Moon drifting away from Earth"),
        cena("Ela se afasta quase quatro centímetros por ano.", ESP, {"lua": True, "c": "afasta"}, "the Moon far from Earth"),
        cena("Sem pressa. Mas sem voltar.", ESP, {"lua": True, "planeta": False}, "lonely Moon in dark space"),
    ],
    longa=[
        cena("E se a Lua sumisse hoje à noite?", ESP, {"lua": True, "c": "aproxima"}, "the Moon above Earth from space"),
        cena("Nada de explosão. Ela só some.", ESP, {"planeta": True, "e": "w"}, "empty space where the Moon was"),
        cena("As noites de lua cheia acabam. O céu fica escuro de verdade.", FLO, {}, "dark forest without moonlight"),
        cena("Os eclipses também acabam. Para sempre.", ESP, {"sol": True, "horizonte": 0.6}, "Sun seen from space"),
        cena("O último eclipse da história já teria acontecido. E ninguém saberia qual foi.", ESP, {"sol": True, "horizonte": 0.65, "c": "afasta"}, "last solar eclipse"),
        cena("O mar continua subindo e descendo, porque o Sol também puxa a água.", B, {"pescador": False}, "calm sea at night"),
        cena("Mas as marés ficam bem menores. Praias, mangues e portos mudariam.", B, {"pescador": False, "c": "afasta"}, "harbor at low tide"),
        cena("Muitos animais seriam afetados. Corais que soltam ovos na lua cheia. Bichos que se guiam pela luz da noite.", FLO, {"luz": False}, "night animals in dark forest"),
        cena("Agora, a parte que quase ninguém sabe.", ESP, {"e": "w"}, "Earth in space"),
        cena("A Lua funciona como um peso que estabiliza a inclinação da Terra.", ESP, {"lua": True, "horizonte": 0.55}, "Earth and Moon, axis line"),
        cena("Sem ela, esse eixo poderia oscilar muito mais ao longo de milhões de anos. E as estações iriam junto.", ESP, {"horizonte": 0.6, "c": "lateral"}, "wobbling Earth"),
        cena("Invernos mais extremos. Verões mais longos. Climas mudando de lugar.", T, {}, "extreme storm"),
        cena("E não é exagero. Marte, que não tem uma lua grande, tem um eixo que já balançou muito mais que o nosso.", ESP, {"planeta": True, "cor_planeta": [170, 80, 50], "horizonte": 0.6}, "planet Mars tilted in space"),
        cena("E tem um detalhe ainda mais estranho.", ESP, {"lua": True}, "the Moon close-up"),
        cena("A Lua já está indo embora.", ESP, {"lua": True, "e": "i"}, "the Moon drifting away"),
        cena("Ela se afasta quase quatro centímetros por ano. Mais ou menos a velocidade em que a sua unha cresce.", ESP, {"lua": True, "c": "afasta"}, "the Moon far from Earth"),
        cena("Sem pressa. Mas sem voltar.", ESP, {"lua": True, "planeta": False}, "lonely Moon in dark space"),
    ],
))

ROTEIROS.append(dict(
    id="06_buraco_terra", linha="B - E se...?", humor="scifi",
    titulo="E se você pulasse num buraco que atravessa a Terra?",
    descricao=("Do Brasil até o outro lado do planeta em uns 40 minutos. 🌍\n"
               "Fontes: cálculo clássico do 'trem gravitacional' (Klotz, American Journal of Physics, 2015); poço de Kola (12,2 km)."),
    hashtags=["#ese", "#curiosidades", "#ciencia", "#fisica", "#terra", "#arquivoimpossivel"],
    curta=[
        cena("E se você pulasse num buraco que atravessa a Terra inteira?", E, {}, "deep vertical tunnel into the Earth, light far below"),
        cena("Do Brasil, você sairia no meio do Oceano Pacífico, ao sul do Japão.", ESP, {"horizonte": 0.55}, "Earth from space, Pacific Ocean"),
        cena("Você cairia cada vez mais rápido. Passaria de vinte e oito mil quilômetros por hora.", E, {"e": "w"}, "falling down a glowing tunnel, speed"),
        cena("No centro da Terra, quase tão quente quanto a superfície do Sol, você flutuaria. Sem peso nenhum.", ESP, {"sol": True, "planeta": False}, "molten glowing core, floating person silhouette"),
        cena("Depois começaria a subir, perdendo velocidade, até chegar do outro lado.", E, {"c": "afasta"}, "tunnel exit with sky light"),
        cena("Em uns quarenta minutos.", ESP, {"horizonte": 0.6, "e": "i"}, "Earth from space"),
        cena("Se ninguém te segurasse lá, você cairia de volta. E ficaria indo e voltando pra sempre.", E, {}, "endless tunnel"),
        cena("A menos que o ar te freasse. Aí você pararia exatamente no centro da Terra.", ESP, {"sol": True, "planeta": False, "e": "i"}, "figure floating in glowing core"),
    ],
    longa=[
        cena("E se você pulasse num buraco que atravessa a Terra inteira?", E, {}, "deep tunnel into the Earth"),
        cena("Do Brasil, você sairia no meio do Oceano Pacífico, ao sul do Japão.", ESP, {"horizonte": 0.55}, "Earth from space, Pacific Ocean"),
        cena("São quase treze mil quilômetros de queda.", E, {"c": "aproxima"}, "tunnel depth"),
        cena("Pra comparar: o buraco mais fundo que a humanidade já cavou tem só doze quilômetros.", CID, {}, "drilling tower at night"),
        cena("Vamos fingir que o calor e a pressão não existem. Você pula.", E, {"e": "w"}, "person jumping into tunnel"),
        cena("E, pra facilitar, vamos tirar o ar do buraco também.", E, {"c": "aproxima"}, "vacuum tunnel"),
        cena("Nos primeiros minutos, você cai cada vez mais rápido.", E, {"c": "aproxima"}, "falling down tunnel"),
        cena("Passa de vinte e oito mil quilômetros por hora. Mais rápido que qualquer bala.", E, {"e": "w"}, "speed lines in tunnel"),
        cena("No centro da Terra, quase tão quente quanto a superfície do Sol, acontece uma coisa estranha.", ESP, {"sol": True, "planeta": False}, "glowing molten core"),
        cena("Você flutua. A Terra te puxa igual pra todos os lados. Peso zero.", ESP, {"sol": True, "planeta": False, "c": "aproxima", "e": "i"}, "floating figure in the core"),
        cena("Depois, você começa a subir, cada vez mais devagar.", E, {"c": "afasta"}, "rising through tunnel"),
        cena("E uns quarenta minutos depois do pulo, chega do outro lado. Parado. No ar.", ESP, {"horizonte": 0.6}, "person at tunnel exit above ocean"),
        cena("Se ninguém te segurar, você cai de novo. E vai e volta, pra sempre, como um pêndulo.", E, {}, "endless tunnel"),
        cena("Mas no mundo real, o ar ia te frear a cada viagem.", E, {"c": "afasta"}, "tunnel with air currents"),
        cena("Cada ida ficaria um pouco mais curta.", E, {}, "tunnel"),
        cena("Até que, um dia, você pararia de vez. Exatamente no centro da Terra.", ESP, {"sol": True, "planeta": False, "e": "i"}, "figure floating still in glowing core"),
    ],
))

ROTEIROS.append(dict(
    id="07_sol_apagasse", linha="B - E se...?", humor="scifi",
    titulo="E se o Sol apagasse agora?",
    descricao=("Você levaria 8 minutos para perceber. ☀️\n"
               "Fontes: NASA (tempo da luz Sol-Terra); estimativas de resfriamento citadas por astrônomos em divulgação científica."),
    hashtags=["#ese", "#curiosidades", "#ciencia", "#sol", "#astronomia", "#arquivoimpossivel"],
    curta=[
        cena("E se o Sol apagasse agora?", ESP, {"sol": True, "horizonte": 0.62, "c": "aproxima"}, "the Sun above Earth from space"),
        cena("Durante oito minutos, você não perceberia nada.", CID, {}, "city at night, normal"),
        cena("A luz do Sol leva oito minutos pra chegar aqui. O que você vê no céu é sempre o passado.", ESP, {"sol": True, "horizonte": 0.62}, "sunlight traveling through space"),
        cena("Aí, de repente: escuro.", ESP, {"noite_cidades": True, "e": "i"}, "Earth in total darkness"),
        cena("As estrelas continuam lá. E Júpiter ainda brilharia por mais de uma hora.", ESP, {"planeta": False}, "starry sky, bright Jupiter"),
        cena("Em uma semana, a temperatura média cairia abaixo de quinze graus negativos.", FLO, {}, "frozen forest at night"),
        cena("Em um ano, uns setenta graus negativos. O mar congelaria por cima.", T, {}, "frozen sea, ice storm"),
        cena("Mas lá no fundo, aquecida pelo calor do próprio planeta, a água continuaria líquida.", B, {"pescador": False, "c": "desce"}, "deep ocean under ice"),
        cena("E quem sobreviveria? Não seríamos nós.", CID, {"apagando": True}, "city lights going out"),
        cena("Seriam micróbios no fundo do mar, que nunca precisaram do Sol.", ESP, {"noite_cidades": False, "horizonte": 0.6, "e": "i"}, "dark Earth, hydrothermal vents glowing"),
    ],
    longa=[
        cena("E se o Sol apagasse agora?", ESP, {"sol": True, "horizonte": 0.62, "c": "aproxima"}, "the Sun above Earth"),
        cena("Durante oito minutos, você não perceberia nada.", CID, {}, "normal city at night"),
        cena("Porque a luz do Sol leva oito minutos pra chegar aqui. O que você vê no céu é sempre o passado.", ESP, {"sol": True, "horizonte": 0.62}, "sunlight traveling through space"),
        cena("E tem mais: a Terra continuaria girando em volta do nada por esses mesmos oito minutos.", ESP, {"horizonte": 0.55, "c": "lateral"}, "Earth orbiting empty space"),
        cena("Depois, seguiria em linha reta, pelo espaço.", ESP, {"horizonte": 0.6, "e": "w"}, "Earth drifting into darkness"),
        cena("E aí, de repente: escuro.", ESP, {"noite_cidades": True, "e": "i"}, "Earth in total darkness"),
        cena("A Lua apaga logo em seguida. Mas Júpiter ainda brilharia por mais de uma hora.", ESP, {"lua": True, "planeta": False}, "dim Moon and bright Jupiter"),
        cena("As plantas param de fazer fotossíntese na hora.", FLO, {}, "dark forest"),
        cena("Sem elas, a comida do planeta começa a acabar.", FLO, {"c": "lateral"}, "wilting forest in the dark"),
        cena("Em uma semana, a temperatura média cairia abaixo de quinze graus negativos.", FLO, {"c": "afasta"}, "frozen forest"),
        cena("Em um ano, uns setenta graus negativos.", T, {}, "ice storm"),
        cena("O mar congelaria por cima. Mas o gelo funcionaria como um cobertor.", B, {"pescador": False}, "frozen sea surface"),
        cena("Lá no fundo, aquecida pelo calor do próprio planeta, a água continuaria líquida por muito tempo.", B, {"pescador": False, "c": "desce"}, "deep ocean under ice"),
        cena("Algumas pessoas poderiam resistir um tempo, perto de vulcões e fontes termais, como na Islândia.", F, {"neblina": True}, "geothermal steam at night"),
        cena("Mas quem herdaria o planeta?", CID, {"apagando": True, "e": "w"}, "city going dark"),
        cena("Micróbios no fundo do mar, perto de fontes de água quente.", ESP, {"horizonte": 0.6}, "hydrothermal vents in the deep sea"),
        cena("Eles nunca viram o Sol. E nunca precisaram dele.", ESP, {"planeta": True, "horizonte": 0.7, "e": "i"}, "dark lonely Earth"),
    ],
))

# ============================================================ LINHA C: MUNDOS IMPOSSÍVEIS
ROTEIROS.append(dict(
    id="08_sombra_mentira", linha="C - Mundos impossíveis", humor="fantasia",
    titulo="A cidade onde a sua sombra denuncia suas mentiras",
    descricao="Cada mentira, um passo. Quem mente muito fica sem sombra. 👤\nConto de ficção do Arquivo Impossível.",
    hashtags=["#conto", "#fantasia", "#ficcao", "#mundoimaginario", "#historias", "#arquivoimpossivel"],
    curta=[
        cena("Existe uma cidade onde ninguém consegue mentir.", CID, {"c": "sobe"}, "fantasy city at night, long shadows"),
        cena("Toda vez que alguém mente, a própria sombra dá um passo pra longe.", COR, {"pisca": False}, "a shadow stepping away from a person in a corridor"),
        cena("Mentira pequena, um passinho. Mentira grande, ela vai embora de vez.", COR, {"porta_aberta": True, "e": "w"}, "shadow walking out a bright door"),
        cena("Lá, os vendedores andam com a sombra coladinha no pé.", CID, {}, "market street at night, lanterns"),
        cena("Os políticos? Andam sempre na sombra dos outros.", CID, {"c": "lateral"}, "people walking in others' shadows"),
        cena("Nos casamentos, ninguém diz sim. Os noivos só ficam parados, debaixo da luz.", J, {"figura": False}, "wedding under a bright lamp"),
        cena("E as crianças aprendem cedo: quem não tem sombra, não merece confiança.", J, {"figura": False}, "child at window, long shadow"),
        cena("Eu nasci lá. E juro: essa história é verdadeira.", J, {"foco": [0.5, 0.45]}, "silhouette by window, lantern light"),
        cena("Pronto. Minha sombra acabou de ir embora.", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "shadow leaving through bright doorway"),
    ],
    longa=[
        cena("Existe uma cidade onde ninguém consegue mentir.", CID, {"c": "sobe"}, "fantasy city at night"),
        cena("Toda vez que alguém mente, a própria sombra dá um passo pra longe.", COR, {"pisca": False}, "shadow stepping away from person"),
        cena("Mentira pequena, um passinho. Mentira grande, ela vai embora de vez.", COR, {"porta_aberta": True, "e": "w"}, "shadow walking out a bright door"),
        cena("Por isso, lá, as ruas são cheias de lâmpadas. Todo mundo quer ver a sombra do outro.", CID, {}, "streets full of lamps"),
        cena("Os vendedores andam com a sombra coladinha no pé. É a melhor propaganda.", CID, {"c": "lateral"}, "market street, lanterns"),
        cena("Os políticos? Andam sempre na sombra dos outros.", CID, {"c": "aproxima"}, "people walking in others' shadows"),
        cena("Os médicos são os mais respeitados. Quando dizem que não vai doer, todo mundo olha pro chão.", COR, {"pisca": False}, "doctor and patient looking at shadows"),
        cena("Nos casamentos, os noivos não dizem sim. Eles só ficam parados, debaixo da luz.", J, {"figura": False}, "wedding under a bright lamp"),
        cena("E as crianças aprendem cedo: quem não tem sombra, não merece confiança.", J, {"figura": False, "c": "aproxima"}, "child at window"),
        cena("Mas tem uma coisa que ninguém conta pros turistas.", COR, {"e": "w"}, "dark alley corridor"),
        cena("As sombras que vão embora não somem. Elas se juntam num bairro escuro, no fim da cidade.", FLO, {}, "dark district of shadows"),
        cena("Dizem que lá tem sombra de gente que mentiu uma vez só. E passou a vida inteira procurando por ela.", FLO, {"c": "lateral"}, "lonely shadow in dark forest"),
        cena("E à noite, quando todo mundo dorme, elas contam umas pras outras todas as mentiras que ouviram.", CID, {"tudo_apagado": True}, "dark sleeping city"),
        cena("Eu nasci lá. E juro: essa história é verdadeira.", J, {"foco": [0.5, 0.45]}, "silhouette by window"),
        cena("Pronto. Minha sombra acabou de ir embora.", COR, {"porta_aberta": True, "figura": True, "e": "i"}, "shadow leaving through bright doorway"),
    ],
))

ROTEIROS.append(dict(
    id="09_biblioteca", linha="C - Mundos impossíveis", humor="fantasia",
    titulo="A biblioteca com um livro para cada vida",
    descricao="Do primeiro choro à última palavra. E o seu livro está aberto agora. 📖\nConto de ficção do Arquivo Impossível.",
    hashtags=["#conto", "#fantasia", "#ficcao", "#biblioteca", "#reflexao", "#arquivoimpossivel"],
    curta=[
        cena("Existe uma biblioteca com um livro pra cada pessoa que já viveu.", COR, {"estantes": True, "pisca": False}, "endless library corridor"),
        cena("Cada livro conta uma vida inteira. Do primeiro choro até a última palavra.", COR, {"estantes": True, "pisca": False, "c": "aproxima"}, "old books glowing on shelves"),
        cena("Ninguém sabe quem escreve.", E, {}, "spiral library staircase"),
        cena("Uma mulher entrou lá procurando o livro do pai.", COR, {"estantes": True, "porta_aberta": True, "figura": True}, "woman silhouette in library doorway"),
        cena("Achou. Leu a última página. Ele tinha falado o nome dela.", J, {"figura": False}, "open book by a window, moonlight"),
        cena("Depois, ela procurou o próprio livro.", COR, {"estantes": True, "pisca": False, "e": "w"}, "searching through shelves"),
        cena("Estava aberto. As letras apareciam sozinhas, enquanto ela vivia.", COR, {"estantes": True, "pisca": False, "c": "aproxima", "e": "i"}, "book writing itself, glowing letters"),
        cena("Ela correu pro final. Quase tudo em branco.", E, {}, "blank pages, spiral of light"),
        cena("Menos uma linha: ela vai fechar este livro e viver diferente.", J, {"foco": [0.6, 0.55]}, "single handwritten line on blank page"),
        cena("Ela fechou. E a última linha mudou.", COR, {"estantes": True, "porta_aberta": True, "e": "i"}, "library door opening to light"),
    ],
    longa=[
        cena("Existe uma biblioteca com um livro pra cada pessoa que já viveu.", COR, {"estantes": True, "pisca": False}, "endless library corridor"),
        cena("Cada livro conta uma vida inteira. Do primeiro choro até a última palavra.", COR, {"estantes": True, "pisca": False, "c": "aproxima"}, "books glowing on shelves"),
        cena("Os corredores não têm fim. E só se entra uma vez na vida.", E, {}, "spiral library staircase"),
        cena("Quem já entrou diz que o cheiro é de papel velho e chuva.", COR, {"estantes": True, "pisca": False, "c": "lateral"}, "old library, rain on windows"),
        cena("Uma mulher chamada Lúcia achou a entrada num sonho, depois do enterro do pai.", COR, {"estantes": True, "porta_aberta": True, "figura": True}, "woman silhouette in doorway"),
        cena("O bibliotecário só disse uma regra: você pode ler o passado de qualquer um. O seu futuro, nunca.", COR, {"estantes": True, "pisca": False}, "old librarian silhouette"),
        cena("Ela achou o livro do pai. Foi direto pra última página.", J, {"figura": False}, "open book by window"),
        cena("A última coisa que ele disse, já sem forças, foi o nome dela.", J, {"figura": False, "c": "aproxima", "e": "w"}, "handwritten name on page"),
        cena("Ela chorou ali mesmo, no chão, por horas.", COR, {"estantes": True, "pisca": False}, "woman sitting on library floor"),
        cena("Ninguém nunca tinha contado isso pra ela. Ele morreu sozinho, de madrugada.", J, {"figura": False, "c": "afasta"}, "empty hospital window at night"),
        cena("Depois, quebrou a regra. Foi procurar o próprio livro.", COR, {"estantes": True, "e": "w"}, "searching shelves"),
        cena("Estava aberto. As letras apareciam sozinhas, enquanto ela vivia.", COR, {"estantes": True, "pisca": False, "c": "aproxima", "e": "i"}, "book writing itself"),
        cena("Ela correu pro final. Quase tudo em branco.", E, {}, "blank pages"),
        cena("Menos uma linha, no meio de uma página vazia:", J, {"foco": [0.6, 0.55]}, "single line on blank page"),
        cena("Ela vai fechar este livro e viver diferente.", J, {"foco": [0.6, 0.55], "c": "aproxima"}, "handwritten sentence glowing"),
        cena("Lúcia fechou o livro. E acordou.", COR, {"estantes": True, "porta_aberta": True}, "library door opening to light"),
        cena("Ela nunca soube o que estava escrito depois.", J, {"figura": False}, "morning window"),
        cena("Mas a última linha já tinha mudado.", COR, {"estantes": True, "porta_aberta": True, "e": "i"}, "glowing book closing"),
    ],
))

ROTEIROS.append(dict(
    id="10_mar_devolve", linha="C - Mundos impossíveis", humor="fantasia",
    titulo="A praia onde o mar devolve tudo o que se perdeu",
    descricao="Chaves, alianças, cartas. Um dia, o mar devolveu uma pessoa. 🌊\nConto de ficção do Arquivo Impossível.",
    hashtags=["#conto", "#fantasia", "#ficcao", "#mar", "#emocionante", "#arquivoimpossivel"],
    curta=[
        cena("Nessa praia, o mar devolve tudo o que alguém perdeu.", B, {"pescador": False}, "quiet beach at night, moonlit sea"),
        cena("Chaves. Alianças. Cartas que nunca foram entregues.", B, {"pescador": False, "c": "aproxima"}, "lost objects on wet sand, moonlight"),
        cena("Ninguém lá chora por coisa perdida. É só esperar a maré.", F, {"c": "afasta"}, "fishing village lighthouse at night"),
        cena("Até que, numa manhã de neblina, o mar devolveu um barco.", F, {"neblina": True, "apagado": True, "e": "w"}, "old boat emerging from fog"),
        cena("Dentro dele, um pescador desaparecido havia quarenta anos.", B, {"e": "i"}, "fisherman in boat, fog, lantern"),
        cena("Mesma roupa. Mesma idade. Molhado e confuso.", B, {"c": "aproxima"}, "young wet fisherman, confused"),
        cena("Para ele, tinha sido só uma noite de tempestade.", T, {}, "storm at sea"),
        cena("Ele subiu a rua de casa e bateu na porta.", COR, {"pisca": False}, "small house door at night"),
        cena("Uma mulher de cabelos grisalhos abriu.", COR, {"porta_aberta": True, "figura": True}, "grey-haired woman in doorway"),
        cena("Ele perguntou: a Dona Rosa está?", J, {}, "silhouette at window with lantern"),
        cena("Ela começou a chorar. E disse: pai?", J, {"foco": [0.5, 0.45], "e": "i"}, "emotional face lit by lantern"),
    ],
    longa=[
        cena("Nessa praia, o mar devolve tudo o que alguém perdeu.", B, {"pescador": False}, "quiet moonlit beach"),
        cena("Chaves. Alianças. Cartas que nunca foram entregues.", B, {"pescador": False, "c": "aproxima"}, "lost objects on wet sand"),
        cena("Um menino perdeu o dente de leite na areia. Na manhã seguinte, estava de volta, embrulhado em alga.", B, {"pescador": False, "c": "lateral"}, "tiny tooth wrapped in seaweed"),
        cena("Ninguém lá chora por coisa perdida. É só esperar a maré.", F, {"c": "afasta"}, "fishing village lighthouse"),
        cena("Mas o mar tem um preço: tudo volta exatamente como era no dia em que se perdeu.", F, {"neblina": True}, "foggy sea"),
        cena("Até que, numa manhã de neblina, o mar devolveu um barco.", F, {"neblina": True, "apagado": True, "e": "w"}, "old boat emerging from fog"),
        cena("Dentro dele, um pescador desaparecido havia quarenta anos.", B, {"e": "i"}, "fisherman in boat, fog"),
        cena("Mesma roupa. Mesma idade. Molhado e confuso.", B, {"c": "aproxima"}, "young wet fisherman"),
        cena("Para ele, tinha sido só uma noite de tempestade.", T, {}, "storm at sea"),
        cena("Ele subiu a rua de casa, estranhando os carros, os postes, as antenas.", CID, {"c": "lateral"}, "modern street at night"),
        cena("Os vizinhos olhavam como se vissem um fantasma. Alguns faziam o sinal da cruz.", CID, {"c": "aproxima"}, "neighbors in windows at night"),
        cena("Bateu na porta. Uma mulher de cabelos grisalhos abriu.", COR, {"porta_aberta": True, "figura": True}, "grey-haired woman in doorway"),
        cena("Ele perguntou: a Dona Rosa está?", J, {}, "silhouette at window with lantern"),
        cena("A mulher ficou um tempo calada. Olhou a roupa dele. As mãos.", J, {"c": "aproxima"}, "woman looking at young man"),
        cena("Começou a chorar. E disse: pai?", J, {"foco": [0.5, 0.45], "e": "i"}, "emotional face lit by lantern"),
        cena("Desde aquele dia, ela vai à praia toda manhã.", B, {"pescador": False, "c": "afasta"}, "woman on beach at dawn"),
        cena("Porque a Dona Rosa morreu há cinco anos. E o mar devolve tudo o que se perdeu.", F, {"neblina": True, "e": "i"}, "lighthouse in fog, hopeful"),
    ],
))


def main():
    for r in ROTEIROS:
        dados = {
            "id": r["id"], "linha": r["linha"], "titulo": r["titulo"], "selo": "Arquivo Impossível",
            "voz": "pm_alex", "velocidade": 1.08, "humor": r["humor"],
            "post": {"titulo": r["titulo"], "descricao": r["descricao"] + "\n" + AVISO_IA, "hashtags": r["hashtags"]},
            "versoes": {"curta": r["curta"], "longa": [{**c, "velocidade": 1.04, "pausa": 0.3} for c in r["longa"]]},
        }
        caminho = PASTA / f"{r['id']}.json"
        caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
        pal = {v: sum(len(c["fala"].split()) for c in r[v]) for v in ("curta", "longa")}
        print(f"{caminho.name}: curta {pal['curta']} palavras, longa {pal['longa']} palavras")


if __name__ == "__main__":
    main()
