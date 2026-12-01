# Identidade do canal e linhas de teste

## Nome e conceito: **Arquivo Impossível**
Um "arquivo" de casos que não deveriam existir: contos com final inesperado, perguntas "E se...?" e
mundos com regras impossíveis. O nome comporta as três linhas sem mudar a marca.

- **@ sugerido:** `@arquivoimpossivel`. Confira se está livre nas 3 plataformas **antes** de criar
  (não consegui checar daqui). Alternativas: `@arquivo.impossivel`, `@oarquivoimpossivel`, `@casosimpossiveis`.
- **Bio:** "Casos que não deveriam existir. Um novo todo dia. 🕯️ Ficção e ciência, sempre sinalizadas."

## Identidade fixa (não mude durante os testes)

| Elemento | Padrão |
|---|---|
| Voz | Microsoft Azure, voz neural pt-BR (definida em `VOZ` no `roteiros/fonte_roteiros.py`). Escolha **uma** voz e use sempre a mesma. |
| Paleta | Noite azul-profunda + luz âmbar. Silhuetas, neblina, granulação de filme. |
| Legenda | Fonte Anton, maiúsculas, branca com contorno preto, **palavra falada em âmbar**, no centro-baixo da tela. |
| Selo | "ARQUIVO IMPOSSÍVEL" no topo, em âmbar (assinatura de marca). |
| Trilha | Drone grave + pulso de "coração", sintetizado (sem risco de direitos autorais). "Boom" + clarão nas viradas. |
| Estrutura | Gancho de afirmação impossível em até 2 s → virada a cada 3 a 6 s → final com reviravolta ou que volta ao começo. |
| Duração | **Toda parte com mais de 1 minuto** (60 a 80 s). O mesmo arquivo vai para TikTok, Shorts e Reels, que aceitam até 3 min. |

### Padrão de título (um por linha)
- **A, Contos:** "O/A [coisa comum] que [faz algo impossível]". Ex.: *O farol que acende sozinho há 100 anos*.
- **B, E se...?:** "E se [evento impossível]?". Ex.: *E se a Lua sumisse hoje à noite?*
- **C, Mundos impossíveis:** "A [lugar] onde [regra impossível]". Ex.: *A cidade onde a sua sombra denuncia suas mentiras*.

## As 3 linhas para testar por 2 semanas

| Linha | O que é | Por que pode funcionar | Risco |
|---|---|---|---|
| **A, Contos de 30 s** | Mini-história de mistério ou terror leve com reviravolta | Alta retenção (todo mundo quer saber o final), muitos comentários com teorias | Terror pesado afasta anunciantes; mantemos o "leve" |
| **B, E se...?** | Cenário impossível explicado com ciência real | Muito compartilhável e "salvável", bom para escolas e curiosos; publis de educação e tecnologia | Exige checagem de fatos (cada roteiro traz as fontes na descrição) |
| **C, Mundos impossíveis** | Lugar com uma regra mágica, contado como lenda | Mais original e difícil de copiar; bom para produto próprio (livro de contos) | Menos "gancho" de curiosidade; depende de boa escrita |

### Como testar (dias 1 a 14)
- 1 vídeo por dia, o **mesmo vídeo nas 3 plataformas** (todos com mais de 1 minuto).
- Cada história ocupa 2 dias (Parte 1 e Parte 2, ver abaixo). Alterne as histórias A → B → C. Em 14 dias, são
  7 histórias: 3 da linha A, 2 da B e 2 da C.
- **Não julgue pelas views.** Anote, para cada vídeo, depois de 72 horas:
  1. **Retenção média** (% do vídeo assistido) e, no YouTube Shorts, "Escolheram assistir" vs "Deslizaram";
  2. **Compartilhamentos + salvamentos** a cada 1.000 views;
  3. **Novos seguidores** a cada 1.000 views.
- **Dia 15:** a linha com melhor média nesses 3 números ganha 60% dos vídeos, a 2ª fica com 30% e a 3ª com 10% (ou sai).
  A planilha `calendario/calendario_30_dias.csv` tem colunas para essas métricas.

## Formato em série: Parte 1 + Parte 2

Todas as histórias são publicadas em duas partes, em dias seguidos e no mesmo horário.

**Por que funciona**
- Quem gostou da Parte 1 tem um motivo concreto para **seguir o perfil** e para **entrar no perfil** atrás da Parte 2.
  Seguidores importam para destravar a monetização: o TikTok exige 10 mil.
- No TikTok, cada parte tem mais de 1 minuto. São **2 vídeos que contam para o pagamento por história**, em vez de 1.
- No YouTube, mais Shorts somam mais views para a meta dos 10 milhões, e a compilação semanal junta as histórias inteiras num vídeo longo, que conta horas assistidas.

**Regras para não virar "isca" (o que derruba o formato)**
1. A Parte 1 precisa **entregar uma história de verdade**, com 3 ou 4 viradas, não só enrolar até o "segue pra ver a parte 2".
2. A Parte 2 começa com **"Parte dois" + 1 frase de resumo**. O algoritmo mostra a Parte 2 para muita gente que não viu a Parte 1.
3. A Parte 2 sai **no dia seguinte, sem falta**. Atrasar ou esquecer gera comentários negativos e perda de seguidores.
4. Quando a Parte 2 sair: **fixe a Parte 1 no perfil** (TikTok e Instagram permitem fixar até 3 vídeos), ligue as duas no
   YouTube pelo campo "Vídeo relacionado" (se aparecer) e coloque as duas na mesma playlist do TikTok (se a conta tiver a opção).
5. No vídeo, o selo do topo mostra **"ARQUIVO IMPOSSÍVEL · PARTE 1"** ou **"· PARTE 2"**, e a Parte 1 termina com
   "Segue o perfil pra ver a parte dois".

**Como saber se está funcionando:** na planilha, compare **visitas ao perfil** e **seguidores por 1.000 views** das Partes 1.
Se a Parte 2 tiver muito menos views que a Parte 1 (menos de 20% dela), a Parte 1 está prometendo mais do que entrega,
ou a Parte 2 não está fácil de achar. Depois das 2 semanas, vale testar também algumas histórias **inteiras num vídeo só**, para comparar.
