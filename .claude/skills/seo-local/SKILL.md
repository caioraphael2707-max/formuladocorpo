---
name: seo-local
description: SEO local para negócios brasileiros (clínicas, academias, restaurantes, lojas, escritórios, prestadores de serviço). Use ao criar ou revisar o site de um negócio com endereço físico ou área de atendimento, quando pedirem "aparecer no Google Maps", "SEO local", "busca perto de mim", "Perfil da Empresa no Google", "Google Meu Negócio", avaliações, ou ao montar páginas de unidade/bairro/cidade. Cobre o que se implementa no site (NAP, páginas locais, JSON-LD, mapa, WhatsApp) e gera o checklist do que o cliente faz fora do site (Perfil da Empresa, avaliações, diretórios). Para SEO técnico geral use seo-audit; para JSON-LD de outros tipos use schema.
metadata:
  author: Axion Sites
  version: 1.0.0
---

# SEO local — Axion Sites

Objetivo: fazer o negócio aparecer no **pacote local do Google** (o mapa com 3 resultados),
no **Google Maps** e nas buscas com intenção local ("dentista em Moema", "academia perto de mim"),
sem inventar nada e sem violar as diretrizes do Google.

## Como o Google ranqueia resultados locais

Segundo o próprio Google, os resultados locais dependem de três fatores:

1. **Relevância** — o quanto o perfil e o site correspondem ao que foi buscado (categoria, serviços, textos).
2. **Distância** — do local da busca até o negócio. **Não dá para otimizar.** Nunca prometer ranking em bairros distantes.
3. **Proeminência** — quão conhecido o negócio é: avaliações (quantidade e nota), menções e links na web, e a posição orgânica do próprio site.

O site influencia relevância e proeminência. O **Perfil da Empresa no Google** (antigo Google Meu Negócio) é o fator individual mais forte e fica fora do site — por isso esta skill sempre produz o checklist da seção 6.

## Regra zero: nada inventado

- Endereço, telefone, horário, CNPJ, registro profissional (CRM, CRO, CREF, OAB…), preços, número de avaliações e nota **só com fonte verificável** (site atual, Perfil da Empresa, material do cliente). Sem fonte → `[PREENCHER: …]`.
- Nunca criar endereço falso, "unidade virtual" ou página de cidade onde o negócio não atende. Isso viola as diretrizes do Google e pode suspender o perfil.
- Nunca escrever depoimento ou avaliação. Só citar avaliações reais, com autorização quando identificarem a pessoa (LGPD).

## 1. Diagnóstico (antes de codar)

Registrar no `docs/BRIEFING.md`, com fonte:

- **Tipo de negócio:** (a) atende no endereço (loja, clínica, academia), (b) vai até o cliente (área de atendimento: encanador, personal, diarista), ou (c) híbrido.
- **NAP canônico:** Nome, Endereço e telefone (*Name, Address, Phone*) **exatamente** como estão no Perfil da Empresa. Esse vira a fonte única da verdade.
- **Unidades:** quantas, com endereço de cada uma.
- **Categoria principal** no Perfil da Empresa (pedir ao cliente ou ver no Maps) e categorias secundárias.
- **Serviços principais** e **bairros/cidades realmente atendidos**.
- **Concorrentes do pacote local:** buscar "[serviço] em [bairro/cidade]" e anotar os 3 do mapa — categoria, nº de avaliações, nota, se têm site. Isso calibra o esforço necessário.
- **Inconsistências de NAP** encontradas na web (telefone antigo, endereço com outra grafia).

## 2. NAP no site

- NAP idêntico ao do Perfil da Empresa em **todas** as páginas (normalmente no rodapé), em **texto HTML**, nunca só em imagem.
- Usar `<address>` para o bloco de contato.
- Telefone clicável: `<a href="tel:+5511XXXXXXXXX">(11) XXXXX-XXXX</a>` (formato E.164 no `href`, formato brasileiro no texto).
- WhatsApp: `<a href="https://wa.me/5511XXXXXXXXX?text=…">` com mensagem pré-preenchida curta e `rel="noopener"`. O botão precisa de texto acessível ("Conversar no WhatsApp"), não só o ícone.
- Mesma grafia sempre: se o perfil diz "Av. Paulista, 1000 – Sala 12", não alternar com "Avenida Paulista 1.000 sl 12".
- Horário de funcionamento visível, igual ao do perfil, incluindo feriados quando o cliente informar.

## 3. Arquitetura de páginas locais

Combinar com a skill `site-architecture`.

- **1 unidade:** a home é a página local. Title no padrão `Serviço principal em Bairro/Cidade | Nome`. H1 com serviço + local quando soar natural.
- **Várias unidades:** uma página por unidade (`/unidades/moema`), cada uma com NAP próprio, horário, fotos **daquela** unidade, como chegar, estacionamento, equipe local e mapa. O link do site em cada Perfil da Empresa aponta para a página **da unidade**, não para a home.
- **Área de atendimento:** página por cidade/região **só** se houver conteúdo real e distinto (obras feitas ali, particularidades, depoimentos de clientes de lá). Páginas que só trocam o nome da cidade = conteúdo duplicado; não fazer.
- **Páginas de serviço:** uma por serviço importante, mencionando o local de forma natural. Linkar serviço ↔ unidade.
- Página **Contato / Como chegar** com mapa, referências ("em frente ao metrô X"), estacionamento, acessibilidade do local.

## 4. Dados estruturados (JSON-LD)

Usar o modelo em [references/localbusiness.jsonld](references/localbusiness.jsonld) e a skill `schema` para validar.

- Usar o **subtipo mais específico** do schema.org: `Dentist`, `MedicalClinic`, `Physician`, `ExerciseGym`, `HealthClub`, `BeautySalon`, `HairSalon`, `DaySpa`, `Restaurant`, `Bakery`, `AutoRepair`, `Plumber`, `Electrician`, `LegalService`, `AccountingService`, `RealEstateAgent`, `Store` (e subtipos)… `LocalBusiness` só se nada encaixar.
- Uma entidade por unidade, na página da unidade, com `@id` estável (`https://site.com/unidades/moema#local`).
- `address` (PostalAddress com `addressRegion` = sigla do estado, `addressCountry` = `BR`, `postalCode` = CEP), `geo` (coordenadas do Perfil da Empresa), `telephone` em E.164, `openingHoursSpecification`, `url`, `image`, `priceRange` só se o cliente confirmar.
- `sameAs` com as URLs oficiais: Instagram, Facebook, link do Google Maps do perfil, LinkedIn etc.
- Área de atendimento: `areaServed` com as cidades/bairros reais.
- **Não marcar `aggregateRating`/`review` próprios.** Desde 2019 o Google não mostra estrelas para avaliações que o próprio negócio publica sobre si (*self-serving reviews*) em `LocalBusiness`/`Organization`. E nunca copiar nota do Google para o schema.
- Validar com o Teste de Pesquisa Aprimorada (search.google.com/test/rich-results) e o validator.schema.org.

## 5. Conteúdo, mapa e performance

- **Mapa sem custo de performance:** o embed do Google Maps pesa centenas de kB. Usar *facade*: imagem estática leve + botão "Ver no mapa / Abrir rotas" que carrega o `<iframe>` ao clicar ou abre o link do Maps. `loading="lazy"` e `title` no iframe.
- Link "Como chegar": `https://www.google.com/maps/dir/?api=1&destination=<endereço codificado>` ou o link de compartilhamento do perfil.
- Fotos reais do local, da fachada e da equipe (com autorização), com `alt` descritivo ("Recepção da clínica na unidade Moema"). Nada de banco de imagens fingindo ser o local.
- Texto que responda o que o cliente local pergunta: onde fica, como chegar, estacionamento, convênios aceitos, formas de pagamento, horário, se precisa agendar. Ajuda também na `ai-seo`.
- FAQ em HTML é útil para usuários e IA; não esperar *rich result* de FAQ do Google (restrito desde 2023).
- Core Web Vitals importam: a maioria das buscas locais é no celular, muitas vezes em 4G.

## 6. Fora do site — checklist para o cliente

O agente **não tem acesso** ao Perfil da Empresa do cliente. Gerar `docs/SEO-LOCAL-CHECKLIST.md` com estes itens marcáveis, para o cliente executar ou autorizar:

**Perfil da Empresa no Google** (business.google.com)
- [ ] Perfil reivindicado e **verificado** pelo dono.
- [ ] Nome **real** do negócio, sem palavras-chave extras ("Clínica X – Dentista Barato SP" viola as diretrizes e pode suspender).
- [ ] Categoria principal mais específica possível + secundárias relevantes.
- [ ] Endereço igual ao do site (ou endereço oculto + área de atendimento, se atende no cliente).
- [ ] Telefone, horário, horários especiais e feriados atualizados.
- [ ] Link do site → página da unidade. Link de agendamento/WhatsApp, se houver.
- [ ] Serviços/produtos cadastrados com descrição.
- [ ] Descrição do negócio (até 750 caracteres) sem links e sem promoções.
- [ ] Fotos reais: fachada, interior, equipe, trabalho — e atualização periódica.
- [ ] Atributos (acessibilidade, Wi-Fi, formas de pagamento…).
- [ ] Postagens periódicas (novidades, eventos).
- [ ] Perguntas e respostas monitoradas.

**Avaliações**
- [ ] Link curto de avaliação (no painel: "Pedir avaliações") enviado após o atendimento, por WhatsApp/e-mail/QR code no balcão.
- [ ] Responder **todas** as avaliações, inclusive negativas, com educação e sem expor dados do cliente (LGPD; em saúde, nunca confirmar que a pessoa é paciente).
- [ ] **Proibido** (diretrizes do Google e CDC): oferecer desconto/brinde em troca de avaliação, pedir só para clientes satisfeitos (*review gating*), comprar avaliações, avaliar o próprio negócio ou concorrentes.

**Consistência na web (citações)**
- [ ] Mesmo NAP em: Bing Places, Apple Business Connect (Apple Maps/Siri), Facebook, Instagram, Waze (conferir se o local aparece no app; se não, sugerir o cadastro pelo próprio app), diretórios do setor (ex.: Doctoralia, iFood, TripAdvisor, Booking — só os que fazem sentido para o ramo).
- [ ] Corrigir ou remover cadastros com telefone/endereço antigos.

**Medição**
- [ ] Google Search Console com o domínio verificado e o sitemap enviado.
- [ ] Desempenho do Perfil da Empresa (ligações, rotas, cliques no site) acompanhado mensalmente.
- [ ] UTM no link do site do perfil (`?utm_source=google&utm_medium=organic&utm_campaign=gbp`) para separar esse tráfego no analytics.

## 7. Auditoria (etapa 6 do fluxo Axion)

Rodar e reportar no formato `arquivo:linha — problema — correção`:

- [ ] NAP idêntico em todas as páginas e igual ao briefing.
- [ ] `tel:` e `wa.me` funcionando (testar clique com `playwright-cli` no celular 390×844).
- [ ] Title/H1/meta de cada página local com serviço + local, sem repetição entre páginas.
- [ ] JSON-LD válido, subtipo correto, sem `aggregateRating` próprio, sem dado `[PREENCHER]` publicado.
- [ ] Mapa com facade; nenhum iframe do Maps carregado antes da interação.
- [ ] Páginas de cidade/bairro com conteúdo realmente distinto (ou removidas).
- [ ] Fotos reais com `alt` descritivo.
- [ ] `docs/SEO-LOCAL-CHECKLIST.md` gerado para o cliente.

## Ao responder

- Separar claramente **o que foi implementado no site** do **que depende do cliente** (checklist).
- Não prometer posição no Maps nem prazo; explicar que distância não é controlável e que avaliações e o Perfil da Empresa pesam mais que o site.
