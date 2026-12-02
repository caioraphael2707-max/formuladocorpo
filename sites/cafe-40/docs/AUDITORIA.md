# Auditoria e testes — Café 40 (2 de dezembro de 2026)

## v2 — paleta "Claro premium" + rolagem cinematográfica

Mudanças pedidas pelo usuário: cores novas (porcelana #F7F3EE, preto #121010, laranja #FF5A1F,
areia #D8CFC4) e animações de rolagem (GSAP + ScrollTrigger). Detalhes no `DESIGN.md` v2.

**Problemas achados pelas screenshots (`qa/2026-12-02-v2/`) e corrigidos**
1. Grão sumia da cena na torra: `svgOrigin` só no `set` e não nos `to` → origem recalculada a
   cada tween e o grão escorregava 2 400px para fora. Corrigido passando `svgOrigin` em todos.
2. Celular: xícara e pires invadiam o título da cena (SVG 368px num palco de 287px, porque
   `height:100%` não resolve em item de grid) → altura do SVG em `34svh`.
3. Cor de toque (`tap-highlight`) ainda era a cereja da v1 → laranja.
4. Teste da âncora "Grãos" no celular: a cena fixada alonga a rolagem suave; espera de 900 → 1800 ms
   (posição final continua 72px, abaixo do cabeçalho).

**Contraste:** o laranja #FF5A1F dá 2,8:1 no claro — usado só como preenchimento com texto preto
(6,1:1), em formas grandes e em texto sobre o espresso (6,0:1). Texto pequeno e foco no claro
usam #B8400F (5,0:1). Texto 17,2:1; secundário 6,5:1.

**Testes:** `qa/teste-funcional.js` 63/63 PASS em 1440×900, 820×1180 e 390×844, console sem
erros, sem rolagem horizontal nas três. Movimento reduzido: 0 ScrollTriggers criados, cena em
estado final estático (4 etapas listadas, xícara cheia). Sem JS: idem, grãos em grade.

**Peso:** GSAP + ScrollTrigger = 46 kB gzip (vendorizados, licença "no charge" da GSAP, uso
comercial permitido). Justificado pela cena fixada com scrub, trilha horizontal e contadores —
sem equivalente CSS com suporte amplo. Total do site ≈ 408 kB sem gzip.

---

## v1


## 1. web-design-guidelines (Vercel) — encontrados e corrigidos

| Local | Problema | Correção |
|---|---|---|
| `index.html` `<title>` | 78 caracteres (corta no Google) | 55 caracteres |
| `index.html` `og:image` | URL relativa é inválida no Open Graph | removido até haver `[domínio]`; comentário no lugar |
| `index.html` marca | "Café 40" sem `translate="no"` / espaço inseparável | aplicado no texto visível |
| `css` `.field-check` | 12px mortos entre caixa e texto do consentimento | espaço virou padding clicável do label |
| `js` abas | estado da aba não refletido na URL | `?cardapio=coados` (link direto funciona) |
| `css` | sem `-webkit-tap-highlight-color` | definido com a cor cereja a 15% |
| `css` toast/cookies | sem `env(safe-area-inset-bottom)` | aplicado |
| `css` | menu mobile e press sem variante de movimento reduzido | desligados em `prefers-reduced-motion` |
| `css` `.field-error::before` | "!" lido por leitor de tela | `content: "!" / ""` |
| `css` `.dialog-body` | rolagem vazava para a página | `overscroll-behavior: contain` |
| `css` `.nav-toggle` | sem hover | adicionado |
| `js` resize | leitura de layout sem `requestAnimationFrame` | agrupado em rAF |

### Regras avaliadas e não aplicadas (justificativa)

- **Title Case em títulos** — regra do inglês (Chicago). Em português o padrão é só a primeira letra maiúscula.
- **Segunda pessoa, evitar primeira** — voz da marca em "nós" ("tiramos", "assamos") é o padrão de comércio de bairro no Brasil; os botões falam com o usuário.
- **Numerais para contagens ("oito banquetas")** — mantido por extenso no título por ritmo editorial; números técnicos (18 g, 60–65 °C, 250 g) estão em numeral.
- **Placeholder terminando em "…"** — num e-mail de exemplo, as reticências pareceriam parte do endereço.
- **Preços sem `Intl.NumberFormat`** — são texto estático do cardápio, não valores calculados. Valores calculados (calculadora) usam `Intl.NumberFormat`.
- **`main:focus { outline: none }`** — o `<main>` recebe foco só pelo "Pular para o conteúdo" (não é controle interativo).
- **Links demo como `<button>`** — WhatsApp, rotas, e-mail e Instagram são botões porque, na demo, não navegam. No site real viram `<a href>`.
- **Links inline com menos de 44px** — "Política de Privacidade" (no consentimento) e "Ler a Política de Cookies" estão dentro de frases: isentos pela WCAG 2.5.8.

## 2. SEO (seo-audit, on-page, ai-seo, seo-local, schema)

- 1 `h1`, hierarquia h2/h3 correta, `lang="pt-BR"`, HTML completo sem depender de JS (bom para IA e buscadores).
- Title 55 caracteres; description 149.
- JSON-LD `CafeOrCoffeeShop` válido, sem `aggregateRating` próprio, sem endereço/telefone inventados.
- NAP com colchetes idênticos no hero, na seção Visite, no rodapé e nas políticas; horário igual em 5 lugares (hero, tabela, rodapé, JSON-LD, JS).
- Mapa é ilustração SVG (zero requisição de terceiros); no real, facade que só carrega o Google Maps no clique.
- **Intencional na demo:** `noindex`, sem `canonical`, sem `sitemap.xml`, sem `og:image` (dependem de domínio real).

## 3. Testes no navegador (playwright-cli)

`qa/teste-funcional.js` — **63/63 PASS** em 1440×900, 820×1180 e 390×844:
sem rolagem horizontal, 1 h1, alvos de toque ≥ 44px; menu mobile (abrir, Esc, foco de volta, fechar ao navegar, âncora não escondida sob o cabeçalho); abas (clique, setas, Home/End, URL, link direto, parâmetro inválido, indicador sem deslize no carregamento); calculadora (20/30/40 g); formulário (vazio, e-mail incompleto, sem consentimento, foco no primeiro erro, clique no texto marca a caixa, "Enviando…", sucesso honesto, campos limpos); janelas (abrir, Esc, ×, clique fora, itens LGPD, link no consentimento não marca a caixa); toast com `aria-live`; cookies (1ª visita, escolha salva, não reaparece, "Preferências" reabre); horário calculado no fuso de São Paulo; skip link e foco visível; console sem erros.

Extras: movimento reduzido (intro e scroll suave desligados) e **sem JavaScript** (cardápio completo, menu visível, nada quebrado) — PASS.

## 4. Problemas achados pelas screenshots e corrigidos

1. Latte art parecia uma pilha de bolinhas → redesenhado como coração.
2. Xícara maior e desalinhada do "4" → mesma altura e base.
3. Ícones "!" de erro visíveis sem erro (`display:flex` anulava `hidden`) → `[hidden]{display:none}`.
4. "BA" quebrando linha só em um rótulo → UF em linha própria nos três.
5. Formulário ocupando meia tela no desktop → duas colunas.
6. Linha do rodapé passando da margem → alinhada ao conteúdo.
7. "40" pequeno no celular → 60vw.
8. Aba "Comidas" cortada no celular → aba "Coados" (espresso tônica foi para Espresso).
9. Indicador da aba deslizando sozinho no carregamento → nasce no lugar.
10. Sem JS, menu vazava sobre o hero no celular → cabeçalho cresce e links em linha.

## 5. Peso

268 KB no total, sem bibliotecas externas: HTML+CSS+JS ≈ 78 KB, fontes 190 KB (2 arquivos variáveis, `preload` da display, `font-display: swap`). Nenhuma imagem raster. GSAP não foi usado: a única sequência automática (xícara do hero) cabe em CSS, conforme a regra "CSS primeiro" do CLAUDE.md.

## 6. Para virar site real

Trocar tudo entre colchetes; confirmar cardápio, preços e horários; fotos reais (fachada, balcão, equipe); remover `noindex` e o aviso de negócio fictício; definir domínio (canonical, sitemap, og:image); ligar WhatsApp/rotas/Instagram de verdade; conectar o formulário a uma ferramenta de e-mail; tirar a etiqueta "Prévia · proposta de site" quando vendido; revisão dos textos legais por advogado.
