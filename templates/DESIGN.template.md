---
version: 1
name: <Cliente> — Design System
description: <Uma frase que descreva a personalidade visual: material, tom, contraste, o que comanda a conversão.>
references:
  # Sistemas do Awesome Design usados como referência (.design-refs/awesome-design-md/design-md/<nome>/DESIGN.md)
  # e O QUE foi aproveitado de cada um. Nunca copiar a identidade inteira.
  - <nome>: <ex.: ritmo editorial de títulos serifados; NÃO a paleta>
client_identity:
  # Somente dados verificáveis. Lacunas ficam como [PREENCHER: …]
  logo: <arquivo/URL ou [PREENCHER: logo vetorial]>
  brand_colors_source: <de onde vieram as cores: logo, fachada, Instagram…>

colors:
  # Papéis, não nomes bonitos. Testar contraste (texto ≥ 4.5:1; texto grande ≥ 3:1).
  canvas: "#"
  surface: "#"
  ink: "#"          # texto principal
  ink-muted: "#"    # texto secundário (validar contraste!)
  hairline: "#"     # divisórias/bordas
  primary: "#"      # UMA cor de ação
  on-primary: "#"
  accent: "#"       # uso raro e intencional
  error: "#"
  success: "#"

typography:
  # Máx. 2 famílias. Declarar fallback e métrica (size-adjust) para evitar CLS.
  display:   { fontFamily: , fontSize: clamp(), fontWeight: , lineHeight: , letterSpacing: }
  heading-1: { fontFamily: , fontSize: clamp(), fontWeight: , lineHeight: , letterSpacing: }
  heading-2: { fontFamily: , fontSize: clamp(), fontWeight: , lineHeight: , letterSpacing: }
  body:      { fontFamily: , fontSize: , fontWeight: , lineHeight: , letterSpacing: }
  small:     { fontFamily: , fontSize: , fontWeight: , lineHeight: , letterSpacing: }
  label:     { fontFamily: , fontSize: , fontWeight: , lineHeight: , letterSpacing: , textTransform: }

spacing:
  base: 4px
  scale: [4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 160]
  section-y: { mobile: , desktop: }
  container: { max: , gutter-mobile: , gutter-desktop: }

radius: { none: 0, sm: , md: , lg: , pill: 999px }   # escolher UMA linguagem de forma

elevation:
  # Preferir hairlines e contraste de superfície a sombras.
  flat: none
  raised: <sombra sutil ou "não usar">

motion:
  easing: { out: cubic-bezier(.2,.7,.2,1), in-out: }
  duration: { micro: 150ms, ui: 240ms, reveal: 600ms }
  principles:
    - Só transform/opacity; nunca `transition: all`
    - Respeitar prefers-reduced-motion
    - <cada animação justifica qual informação/sensação comunica>

breakpoints: { sm: 480px, md: 768px, lg: 1024px, xl: 1440px }
---

## Overview
<Parágrafo: quem é o cliente, para quem fala, qual sensação o site deve provocar e por quê.>

## Colors
<Como as cores se distribuem (ex.: 80% canvas, 15% ink, 5% primary). Onde a cor de ação aparece e onde NÃO aparece.>

## Typography
<Hierarquia, uso de cada nível, regras de quebra de linha (text-wrap: balance em títulos), tabular-nums em números.>

## Layout
<Grid, ritmo vertical entre seções, filosofia de espaço em branco, estratégia mobile-first.>

## Imagery
<Estilo de fotografia/ilustração, proporções fixas (ex.: 4:5 retratos, 16:9 ambientes), tratamento de cor, origem das imagens (do cliente / banco / [PREENCHER]).>

## Components
### Navigation
### Hero
### Buttons (default / hover / active / focus-visible / disabled / loading)
### Forms (label, erro inline, autocomplete, inputmode)
### Cards / Lists
### Footer (incluir rodapé legal — skill politica-antiprocesso-axion-sites)
### Signature component
<O elemento que só este site tem.>

## Motion
<Intro, reveals por seção, microinterações — com o propósito de cada uma.>

## Responsive
<O que muda em cada breakpoint: ordem, tamanhos, o que some, alvos de toque ≥ 44px.>

## Do's and Don'ts
### Do
### Don't
