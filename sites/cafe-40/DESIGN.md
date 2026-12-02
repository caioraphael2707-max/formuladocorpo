---
version: 1
name: Café 40 — Design System
description: Cafeteria de bairro desenhada a partir do próprio grão — fundo verde-acinzentado do café cru, texto na cor da torra escura e a cereja do café como única cor de ação. A personalidade vem de um numeral gigante "40" em que o zero é uma xícara vista de cima.
references:
  - starbucks: ritmo de faixas de cor (claro → claro → faixa escura → claro → rodapé escuro) e cores com papéis fixos; pressionar botão com scale(.97). NÃO o verde nem a tipografia.
  - nike: contraste tipográfico extremo — numeral display enorme como imagem principal no lugar de foto. NÃO o preto e branco nem a caixa alta em tudo.
  - oura: espaço vazio como pausa entre capítulos. Invertido: aqui a sans carrega emoção (display) e a serifada carrega leitura; NÃO a paleta creme.
client_identity:
  logo: "Café 40" em Bricolage Grotesque condensada + zero-xícara (SVG próprio)
  brand_colors_source: cores do grão de café (cru, torrado, cereja); cliente fictício

colors:
  canvas: "#DFE4D3"       # grão verde — fundo principal
  surface: "#F4F5EE"      # flor do café — seções alternadas, inputs, janelas
  ink: "#221812"          # torra — texto e faixas escuras (13.4:1 no canvas)
  ink-muted: "#5B524A"    # texto secundário (5.9:1 canvas, 7.0:1 surface)
  hairline: "#B9BFAD"     # divisórias decorativas apenas
  control-border: "#7C8270" # borda de input (3.6:1, WCAG 1.4.11)
  primary: "#9C1B30"      # cereja — botão principal, foco, destaque (6.2:1 canvas)
  on-primary: "#F4F5EE"   # 7.3:1
  crema: "#C98B4E"        # SÓ dentro da xícara/ilustrações e texto grande sobre torra (6.0:1)
  cereja-claro: "#E8A0A8" # links/foco sobre a faixa escura (8.3:1 em ink)
  success: "#2D6A3E"      # "aberto agora", sucesso de formulário (5.0:1)
  error: "#9A3A0E"        # erro de formulário (5.4:1 canvas, 6.4:1 surface)

typography:
  display:   { fontFamily: Bricolage Grotesque, fontSize: "clamp(9rem, 32vw, 26rem)", fontWeight: 800, fontStretch: 75%, lineHeight: .8, letterSpacing: -0.04em }
  heading-1: { fontFamily: Bricolage Grotesque, fontSize: "clamp(2.1rem, 5.2vw, 4rem)", fontWeight: 700, fontStretch: 85%, lineHeight: 1.02, letterSpacing: -0.02em }
  heading-2: { fontFamily: Bricolage Grotesque, fontSize: "clamp(1.8rem, 4vw, 3rem)", fontWeight: 700, fontStretch: 85%, lineHeight: 1.05, letterSpacing: -0.015em }
  heading-3: { fontFamily: Bricolage Grotesque, fontSize: 1.25rem, fontWeight: 650, lineHeight: 1.2 }
  body:      { fontFamily: Newsreader, fontSize: "1.125rem (18px)", fontWeight: 400, lineHeight: 1.55 }
  small:     { fontFamily: Newsreader, fontSize: .9375rem, lineHeight: 1.5 }
  ui:        { fontFamily: Bricolage Grotesque, fontSize: 1rem, fontWeight: 600, lineHeight: 1.2 }   # botões, abas, nav, preços

spacing:
  base: 4px
  scale: [4, 8, 12, 16, 24, 32, 48, 64, 96, 128]
  section-y: { mobile: 72px, desktop: 128px }
  container: { max: 1200px, gutter-mobile: 20px, gutter-desktop: 40px }

radius: { none: 0, sm: 6px, md: 14px, pill: 999px }  # pílula só em botões; 14px nos rótulos/janelas; o resto é reto

elevation:
  flat: none
  raised: "0 1px 0 rgba(34,24,18,.08), 0 12px 32px -16px rgba(34,24,18,.35)"  # só toast, janelas e aviso de cookies

motion:
  easing: { out: "cubic-bezier(.2,.7,.2,1)", spring: "cubic-bezier(.34,1.4,.64,1)" }
  duration: { micro: 140ms, ui: 240ms, intro: 1100ms }
  principles:
    - Só transform/opacity; nunca transition: all
    - Uma única sequência automática (a xícara do hero); o resto responde ao usuário
    - prefers-reduced-motion — nível 1: sem intro nem giro; transições de UI viram fade de 1 frame
    - Nenhum texto escondido esperando scroll

breakpoints: { sm: 480px, md: 768px, lg: 1024px, xl: 1440px }
---

## Overview
O Café 40 é um café de bairro: as pessoas vêm a pé, olham o cardápio no celular na
calçada e querem saber se está aberto. A página tem que responder isso em um olhar e ter
uma assinatura que ninguém confunda com outra cafeteria: o "40" gigante cujo zero é a
xícara vista de cima, com o desenho da crema.

## Colors
80% grão verde/flor, 15% torra (texto e duas faixas escuras), 5% cereja. A cereja aparece
apenas no botão principal ("Como chegar"), no foco do teclado, na aba ativa e no pino do
mapa. A crema nunca é cor de texto sobre fundo claro.

## Typography
Bricolage Grotesque (variável, eixo de largura) é a voz: o numeral e os títulos em
largura condensada (75–85%). Newsreader é a leitura, sempre em 18px+ e linhas ≤ 68ch.
Preços em `tabular-nums`. `text-wrap: balance` nos títulos. Sem itálico de destaque,
sem rótulo em caixa alta acima de título.

## Layout
Mobile-first. Ritmo de faixas: hero (canvas) → a casa (surface) → cardápio (canvas) →
grãos (torra, escura) → receita (surface) → visite (canvas) → rodapé (torra).
Cada seção tem um alinhamento diferente: hero assimétrico, casa em coluna estreita
deslocada, cardápio em lista larga, grãos em linha de rótulos, receita em duas colunas,
visite em grade de dados.

## Imagery
Sem fotos (negócio fictício; foto de banco fingindo ser o local é proibida). Imagem =
tipografia + SVG próprio: xícara-zero, rótulo de pacote, mapa ilustrado da quadra.
Num cliente real: fotos da fachada, do balcão e das mãos tirando café, proporção 4:5.

## Components
### Navigation
Barra fixa de 64px, logotipo à esquerda, 4 links, botão "Como chegar". No celular, menu
em painel com `aria-expanded`, fecha com Esc e ao escolher um link.
### Hero
Texto à esquerda (H1, parágrafo, dois botões, status de funcionamento); "40" à direita,
sangrando a margem. No celular o "40" vem primeiro, menor, e o texto abaixo.
### Buttons
Primário: pílula cereja, texto flor. Secundário: pílula com borda torra 2px. Hover escurece
5%; active scale(.97); focus-visible anel 3px cereja com offset 3px; loading "Enviando…".
### Forms
Label visível, `type="email"`, `autocomplete="email"`, `spellcheck="false"`, erro inline
com `aria-describedby` + `aria-invalid`, foco vai para o campo com erro.
### Cardápio
Abas ARIA (setas do teclado navegam); linha = nome + descrição + preço alinhado à direita
com pontilhado; alergênicos em texto pequeno por item.
### Rótulo de grão (componente assinatura secundário)
Etiqueta de pacote: região grande, processo, notas, "torra da semana". Fundo flor sobre a
faixa torra.
### Footer
NAP, horário, dados legais entre colchetes, links das políticas, preferências de cookies,
avisos (preços, alergênicos), etiqueta "Prévia · proposta de site".

## Motion
Intro (1 vez, ~1,1s): o "4" sobe por máscara, os anéis da crema abrem do centro e o
desenho do latte gira 40°. Abas: indicador desliza. Calculadora: nível de água da jarra
acompanha. Toast entra de baixo. Botões: press. Nada mais.

## Responsive
< 768px: uma coluna, "40" com 70vw, alvos de toque ≥ 44px, cardápio sem pontilhado
(preço abaixo do nome se não couber). ≥ 1024px: hero em 2 colunas, receita em 2 colunas.

## Do's and Don'ts
### Do
- Responder "está aberto?" no primeiro olhar.
- Marcar todo conteúdo de exemplo como exemplo.
### Don't
- Fundo creme + serifa + terracota (clichê de café).
- Fotos de banco fingindo ser o local; depoimentos inventados; "o melhor café da cidade".
- Fade-in em toda seção.
