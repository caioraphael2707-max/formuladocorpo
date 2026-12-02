# Axion Sites — processo padrão de criação de sites

Este repositório segue o fluxo de estúdio da Axion Sites. Vale para todo site novo
ou reformulação. Objetivo: sites com direção de arte própria, tecnicamente sólidos e
testados em navegador real, sem aparência genérica de IA.

## Setup (toda sessão nova — o container é efêmero)

```bash
./scripts/setup-axion.sh
```

Instala o `playwright-cli` se faltar e baixa a biblioteca Awesome Design em
`.design-refs/` (fora do git). As skills já ficam versionadas em `.claude/skills/`
(travadas em `skills-lock.json`; atualizar com `npx skills update -p`).

## Ferramentas

| Ferramenta | Onde | Uso |
|---|---|---|
| `web-design-guidelines` (Vercel) | `.claude/skills/` | Auditoria de código de UI: acessibilidade, foco, formulários, animação, tipografia, performance. Saída `arquivo:linha`. |
| `image-to-code` (Leonxlnx) | `.claude/skills/` | Disciplina de referência visual → código: análise profunda, extração de tipografia/cor/espaçamento, regras anti-“AI slop”. |
| `playwright-cli` (Microsoft) | `.claude/skills/` + binário global | Navegador real: navegar, clicar, preencher, redimensionar, screenshots, console. |
| Awesome Design (VoltAgent) | `.design-refs/awesome-design-md/design-md/*/DESIGN.md` | 84 sistemas visuais de referência (cores, tipo, espaçamento, componentes, do/don't). |
| `site-sem-cara-de-ia` (conta) | skill da conta | Direção de arte própria, copy específica, animação com propósito. |
| `politica-antiprocesso-axion-sites` (conta) | skill da conta | Rodapé legal, LGPD, termos, cookies, avisos por ramo, honestidade de conteúdo. |

### SEO (`.claude/skills/`)

| Skill | Origem | Uso |
|---|---|---|
| `site-architecture` | coreyhaines31/marketingskills | Etapa 1–2: quais páginas, hierarquia, URLs, navegação, links internos. |
| `schema` | coreyhaines31/marketingskills | Etapa 4: JSON-LD (LocalBusiness, horário, endereço, avaliações reais). Nunca inventar dados no schema. |
| `seo-audit` | coreyhaines31/marketingskills | Etapa 6: auditoria técnica (indexação, canonical, sitemap, robots, Core Web Vitals, SEO local). |
| `on-page` | Illyism/seo-skills | Etapa 6: checagem rápida de title, H1, meta, HTML renderizado no servidor. |
| `ai-seo` | coreyhaines31/marketingskills | Etapa 6: legibilidade para ChatGPT/Perplexity/AI Overviews (robots de IA, llms.txt, conteúdo citável). |
| `seo-local` | Axion (própria) | Etapas 1, 4 e 6 em negócio local: NAP, páginas de unidade, JSON-LD local, mapa leve, WhatsApp, e `docs/SEO-LOCAL-CHECKLIST.md` para o cliente (Perfil da Empresa, avaliações, citações). |

Ahrefs/Semrush citados nas skills são opcionais (não temos). Marcas “◆ Verified Partner” na
coleção de marketing são parcerias comerciais do autor — não tratar como recomendação.

### Animação (`.claude/skills/`)

| Skill | Origem | Uso |
|---|---|---|
| `gsap-core`, `gsap-timeline` | greensock/gsap-skills (oficial) | Intro, sequências, stagger, `gsap.matchMedia()` para responsivo e reduced-motion. |
| `gsap-scrolltrigger` | greensock/gsap-skills (oficial) | Animações ligadas à rolagem, pin, scrub, parallax. |
| `gsap-performance` | greensock/gsap-skills (oficial) | Transforms, sem layout thrashing, `will-change` com parcimônia. |
| `micro-interaction` | iart-ai/web-animation-skills | Hover, press, toggles, menus, toasts, modais. |
| `page-transition-animation` | iart-ai/web-animation-skills | Transições entre páginas (View Transitions API). |
| `60fps-animation` | iart-ai/web-animation-skills | Diagnóstico e correção de travamentos. |
| `accessible-animation` | iart-ai/web-animation-skills | Reduced-motion em níveis (não “tudo ou nada”); WCAG 2.3.3. |

Regra de escolha: CSS nativo primeiro para efeitos simples; GSAP só quando houver
sequência/rolagem que justifique o peso (~25 kB gz core + ScrollTrigger).

### Adaptação obrigatória do image-to-code

A skill foi escrita para o Codex e manda **gerar imagens** de design antes de codar.
Este ambiente **não tem gerador de imagens**. Não fingir que gerou. Substituir a etapa
de geração por uma destas fontes, nesta ordem de preferência:

1. Imagens fornecidas pelo cliente/usuário (prints, mockups, Figma exportado, fotos de material da marca).
2. Screenshots de sites de referência reais do segmento, capturados com `playwright-cli`
   em `qa/refs/` — usados para estudar composição, nunca para copiar.
3. Mockup estático em HTML/CSS de cada seção, renderizado e capturado com `playwright-cli`
   (1440×900 e 390×844), servindo como “imagem de referência” aprovável antes do build completo.

Todo o resto da skill continua valendo: análise profunda (seções 8–9), extração de
texto/tipografia/espaçamento/cor (21–25), anti-drift (27), anti-slop (29), herói limpo
visível em notebook pequeno (14–15), sem cards dentro de cards (16).

## Fluxo obrigatório

1. **Pesquisa do cliente** — site atual, redes, Google Maps, materiais. Registrar em
   `docs/BRIEFING.md` com a fonte de cada dado. Nada inventado: lacuna vira
   `[PREENCHER: …]`. Em reformulação, inventariar funcionalidades existentes antes de mexer.
2. **Design system** — estudar 2–4 sistemas em `.design-refs/` próximos do posicionamento
   do cliente; criar `DESIGN.md` na raiz a partir de `templates/DESIGN.template.md`,
   dizendo o que foi aproveitado de cada referência. As cores partem da identidade real do cliente.
3. **Referências visuais** — conforme a adaptação acima. Analisar composição, proporções,
   tipografia, cor, textura, luz e comportamento antes de codar. Mostrar ao usuário antes do build.
4. **Desenvolvimento** — seguir o `DESIGN.md` como contrato (tokens em CSS custom
   properties). Semântico, mobile-first, componentes reutilizáveis, imagens otimizadas
   (AVIF/WebP, `width`/`height`, lazy abaixo da dobra), fontes com `font-display: swap`.
   Title/meta/H1 únicos por página, sitemap.xml, robots.txt e JSON-LD (`schema`).
   Negócio com endereço ou área de atendimento → aplicar `seo-local`.
5. **Animação** — planejada por seção, com propósito (skills `gsap-*`, `micro-interaction`,
   `page-transition-animation`, `accessible-animation`); só `transform`/`opacity`;
   `prefers-reduced-motion`; nada que bloqueie conteúdo ou derrube o LCP.
6. **Auditoria** — rodar `web-design-guidelines` sobre os arquivos de UI, `seo-audit` +
   `on-page` + `ai-seo` sobre as páginas e `60fps-animation` se houver travamento. Corrigir
   todos os itens (ou justificar por escrito os que não se aplicam).
7. **Testes no navegador** — `playwright-cli` em 1440×900, 820×1180 e 390×844: todas as
   seções, links, menu mobile, formulários (válido e inválido), foco por teclado, console sem
   erros, sem rolagem horizontal. Screenshots em `qa/<data>/`; **olhar cada uma** e listar problemas.
8. **Refinamento** — comparar com as referências do passo 3, atacar os pontos mais fracos,
   repetir 6–7 até ficar consistente. Só mudanças justificadas.

## Regras permanentes

1. Nunca inventar informação sobre o cliente; não alterar dados comerciais sem confirmação.
2. Nunca ignorar a identidade visual da empresa.
3. Nunca entregar visual genérico de IA (gradiente roxo, cards genéricos, herói centralizado padrão, emojis como ícones).
4. Nunca usar referência visual sem entender sua composição.
5. Mobile é prioridade, não adaptação.
6. Nunca entregar animação quebrada; nunca sacrificar velocidade por efeito.
7. Nunca considerar finalizado sem auditoria + testes em navegador com screenshots revisadas.
8. Preservar funcionalidades existentes em reformulações.
9. Qualidade acima de quantidade de efeitos; cada projeto com personalidade própria.
10. Não executar comandos destrutivos nem substituir configurações sem autorização.

## Comandos úteis de QA

```bash
npx serve . -l 4173 &              # ou o dev server do projeto
playwright-cli open http://localhost:4173
playwright-cli resize 390 844 && playwright-cli screenshot --filename=qa/<data>/mobile-hero.png
playwright-cli snapshot            # árvore acessível com refs (e1, e2…) para click/fill
playwright-cli console             # erros de JS
playwright-cli close
```
