# Briefing — Café 40 (negócio FICTÍCIO)

> Projeto de demonstração do fluxo da Axion Sites. O Café 40 não existe.
> Por isso não houve pesquisa de cliente: tudo abaixo marcado como **[exemplo]** é
> conteúdo plausível inventado para a demo, e tudo entre `[colchetes]` é dado que um
> cliente real precisaria fornecer. Regra da Axion: nada disso vai ao ar como se fosse real.

## Em uma linha
Cafeteria de bairro com café especial (espresso e coados) e pão de fermentação natural,
para quem mora ou trabalha perto. **Ação única:** ir até o café ("Como chegar").
Ação secundária: consultar o cardápio.

## Dados do negócio

| Dado | Valor | Fonte |
|---|---|---|
| Nome fantasia | Café 40 | Pedido do usuário |
| Origem do nome | Número da porta (premissa da demo) | [exemplo] |
| Razão social | `[Razão social]` | — |
| CNPJ | `[CNPJ]` | — |
| Endereço | `[Rua]`, 40 – `[Bairro]`, `[Cidade]`/`[UF]`, CEP `[CEP]` | — |
| WhatsApp / telefone | `[WhatsApp]` | — |
| E-mail | `[e-mail]` | — |
| Instagram | `[@instagram]` | — |
| Horário | Seg–sex 7h–19h, sáb 8h–16h, dom fechado | [exemplo] |
| Cardápio e preços | ver site | [exemplo] |
| Grãos | regiões e processos reais do Brasil; sem nomes de fazenda | [exemplo] |
| Fotos | nenhuma — a identidade é tipográfica e ilustrada em SVG | — |

## Público
Moradores e quem trabalha no bairro: café da manhã rápido (7h–9h), pausa da tarde,
gente que compra grão para passar em casa. Acesso majoritário pelo celular, na rua.

## Vocabulário do ramo usado no design
Crema, xícara vista de cima, rótulo de pacote de café (origem, processo, data de torra,
notas sensoriais), proporção 1:16, moagem, balcão, quadro de giz do cardápio.
Cores tiradas do grão: grão verde (cru), torra, cereja do café.

## Funcionalidades
- Cardápio em abas (espressos, coados, comidas) com alergênicos por item.
- Status "aberto agora / fechado" calculado no fuso de São Paulo a partir do horário.
- Calculadora de receita do coado (gramas de café → água).
- Formulário "aviso de grão novo" (sem backend: estado de sucesso simulado e declarado).
- Links de WhatsApp, rotas e Instagram em modo demonstração (avisam em vez de abrir link quebrado).
- Políticas de Privacidade, Termos e Cookies em janelas; aviso de cookies com escolha salva.

## Decisões de SEO para a demo
- `noindex` em todas as páginas: um negócio fictício não deve aparecer no Google.
- JSON-LD `CafeOrCoffeeShop` só com dados não sensíveis; endereço, telefone e `geo`
  ficam de fora até existirem dados reais (regra da skill `seo-local`).
- Sem `canonical` e sem `sitemap.xml` até haver domínio definido (`[domínio]`).
