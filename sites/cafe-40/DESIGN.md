---
version: 2  # v2: paleta "Claro premium" e rolagem cinematográfica (escolhas do usuário)
name: Café 40 — Design System
description: Cafeteria de bairro em porcelana clara, tinta quase preta e um laranja vivo como única cor de ação; a página conta o caminho do grão até a xícara pela rolagem. A personalidade vem de um numeral gigante "40" em que o zero é uma xícara vista de cima.
references:
  - starbucks: ritmo de faixas de cor (claro → claro → faixa escura → claro → rodapé escuro) e cores com papéis fixos; pressionar botão com scale(.97). NÃO o verde nem a tipografia.
  - nike: contraste tipográfico extremo — numeral display enorme como imagem principal no lugar de foto. NÃO o preto e branco nem a caixa alta em tudo.
  - oura: espaço vazio como pausa entre capítulos. Invertido: aqui a sans carrega emoção (display) e a serifada carrega leitura; NÃO a paleta creme.
client_identity:
  logo: "Café 40" em Bricolage Grotesque condensada + zero-xícara (SVG próprio)
  brand_colors_source: paleta "Claro premium" escolhida pelo usuário (porcelana, preto, laranja vivo, areia); cliente fictício

colors:
  canvas: "#F7F3EE"       # porcelana — fundo principal
  surface: "#EFE8DF"      # seções alternadas
  paper: "#FFFFFF"        # inputs, janelas, rótulos
  ink: "#121010"          # texto (17.2:1 no canvas)
  espresso: "#17110E"     # faixas escuras (grãos, rodapé)
  ink-muted: "#5E5650"    # texto secundário (6.5:1 canvas)
  hairline: "#D8CFC4"     # areia — divisórias decorativas apenas
  control-border: "#8A8078" # borda de input (3.9:1 no paper, 3.5:1 no canvas — WCAG 1.4.11)
  primary: "#FF5A1F"      # laranja — SÓ preenchimento (botão, pino, barras) com texto ink (6.1:1) ou texto sobre espresso (6.0:1). Sobre o claro dá 2.8:1: nunca texto pequeno
  on-primary: "#121010"
  primary-text: "#B8400F" # laranja escurecido para texto pequeno e anel de foco no claro (5.0:1)
  crema: "#C98B4E"        # só dentro das ilustrações
  success: "#2D6A3E"
  error: "#9A3A0E"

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
  library: GSAP 3.15 + ScrollTrigger (vendorizado em js/vendor/, ~45 kB gz). Justificativa (regra "CSS primeiro" do CLAUDE.md): cenas fixadas com scrub, trilha horizontal e contadores ligados à rolagem não têm equivalente CSS com suporte amplo.
  easing: { out: "cubic-bezier(.2,.7,.2,1)", spring: "cubic-bezier(.34,1.4,.64,1)", scroll: "none (scrub)" }
  duration: { micro: 140ms, ui: 240ms, intro: 1100ms }
  principles:
    - Só transform/opacity (e atributo fill nas cores do grão, em SVG pequeno)
    - Todo conteúdo existe no HTML; sem JS / sem GSAP / movimento reduzido → estado estático completo
    - prefers-reduced-motion — cenas fixadas, trilha horizontal e giro desligados (gsap.matchMedia)
    - ScrollTrigger.refresh() quando o layout muda (fontes, aba, mensagens do formulário)

breakpoints: { sm: 480px, md: 768px, lg: 1024px, xl: 1440px }
---

## Overview
O Café 40 é um café de bairro: as pessoas vêm a pé, olham o cardápio no celular na
calçada e querem saber se está aberto. A página tem que responder isso em um olhar e ter
uma assinatura que ninguém confunda com outra cafeteria: o "40" gigante cujo zero é a
xícara vista de cima, com o desenho da crema.

## Colors
85% porcelana/areia, 10% preto (texto, faixa dos grãos, rodapé), 5% laranja. O laranja
aparece no botão principal, no "40" da marca, no pino do mapa, nas barras de progresso e
no brilho da cena de extração. Em texto pequeno sobre o claro usa-se `primary-text`.

## Typography
Bricolage Grotesque (variável, eixo de largura) é a voz: o numeral e os títulos em
largura condensada (75–85%). Newsreader é a leitura, sempre em 18px+ e linhas ≤ 68ch.
Preços em `tabular-nums`. `text-wrap: balance` nos títulos. Sem itálico de destaque,
sem rótulo em caixa alta acima de título.

## Layout
Mobile-first. Ritmo de faixas: hero (canvas) → a casa (surface) → cardápio (canvas) →
do grão à xícara (cena fixada) → grãos (espresso, escura) → receita (surface) → visite (canvas) → rodapé (espresso, marca gigante).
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
Primário: pílula laranja, texto preto. Secundário: pílula com borda torra 2px. Hover escurece
5%; active scale(.97); focus-visible anel 3px `primary-text` (laranja sobre faixas escuras) com offset 3px; loading "Enviando…".
### Forms
Label visível, `type="email"`, `autocomplete="email"`, `spellcheck="false"`, erro inline
com `aria-describedby` + `aria-invalid`, foco vai para o campo com erro.
### Cardápio
Abas ARIA (setas do teclado navegam); linha = nome + descrição + preço alinhado à direita
com pontilhado; alergênicos em texto pequeno por item.
### Rótulo de grão (componente assinatura secundário)
Etiqueta de pacote: região grande, processo, notas, "torra da semana". Fundo branco (paper) sobre a
faixa torra.
### Footer
NAP, horário, dados legais entre colchetes, links das políticas, preferências de cookies,
avisos (preços, alergênicos), etiqueta "Prévia · proposta de site".

## Motion
Intro (1 vez): o "4" sobe por máscara e a xícara gira. Rolagem cinematográfica:
1. **Hero** — ao rolar, o "4" desliza para fora e a xícara gira como café sendo mexido.
2. **Do grão à xícara** (cena fixada, ~3 telas) — grão cru verde → torra (verde → dourado →
   marrom, contador 25 → 205 °C) → moagem (o grão explode em 44 partículas que a máquina
   puxa; 0 → 18 g) → extração (xícara chega, espresso escorre, crema; 0 → 28 s). Texto e
   barras de progresso trocam junto. No celular a cena empilha ilustração e texto.
3. **Grãos da semana** (≥ 1024px) — trilha horizontal fixada; cada rótulo endireita ao entrar.
4. **Visite** — o pino cai no mapa com quique.
5. **Rodapé** — a marca "Café 40" gigante sobe no fim.
Micro: indicador das abas, nível da jarra, toast, press dos botões.

## Responsive
< 768px: uma coluna, "40" com 70vw, alvos de toque ≥ 44px, cardápio sem pontilhado
(preço abaixo do nome se não couber). ≥ 1024px: hero em 2 colunas, receita em 2 colunas.

## Do's and Don'ts
### Do
- Responder "está aberto?" no primeiro olhar.
- Marcar todo conteúdo de exemplo como exemplo.
### Don't
- Fundo creme + serifa + terracota (clichê de café); laranja como cor de texto pequeno no claro.
- Fotos de banco fingindo ser o local; depoimentos inventados; "o melhor café da cidade".
- Fade-in em toda seção.
