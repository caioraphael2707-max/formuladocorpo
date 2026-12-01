# Postagem automática: o que dá, como configurar, quais os riscos

## Resumo: o que eu recomendo
1. **Semanas 1 a 4: agendadores nativos e grátis.** O `produzir.py` gera o `postagem.txt` com título, descrição e
   hashtags de cada plataforma. Você agenda a semana inteira de uma vez, em uns 30 min:
   - **YouTube**: YouTube Studio > Enviar > Programar.
   - **Instagram**: Meta Business Suite > Planejador (agenda Reels).
   - **TikTok**: TikTok Studio no computador > Publicar > Programar (agenda com até alguns dias de antecedência).
2. **Quando o canal provar que funciona:** automatize o YouTube pela API (script pronto) e use um agendador pago
   que já tenha acesso aprovado às APIs do TikTok e do Instagram (Metricool, mLabs ou similares).

## YouTube: envio pela API (script pronto: `pipeline/publicar_youtube.py`)

### Configuração (uma vez, uns 20 min)
1. Acesse console.cloud.google.com e crie um projeto (ex.: "arquivo-impossivel").
2. Em **APIs e serviços > Biblioteca**, ative a **YouTube Data API v3**.
3. Em **Tela de consentimento OAuth**: tipo "Externo", preencha nome e e-mail e adicione seu e-mail como **usuário de teste**.
4. Em **Credenciais > Criar credencial > ID do cliente OAuth > App para computador**. Baixe o JSON.
5. Salve o arquivo como `credenciais/client_secret.json` (a pasta está no `.gitignore`; **nunca** publique esse arquivo).
6. `pip install google-api-python-client google-auth-oauthlib`
7. Teste sem enviar: `python pipeline/publicar_youtube.py roteiros/01_farol.json --teste`
8. Envio real e agendado: `python pipeline/publicar_youtube.py roteiros/01_farol.json --quando "2026-12-07 19:30"`
   Na 1ª vez, abre o navegador para você autorizar o canal.

### O que o script faz
- Sobe como **privado** com data de publicação (`publishAt`). O YouTube publica sozinho na hora.
- Marca **"conteúdo alterado ou sintético"** (`containsSyntheticMedia`), por segurança. Use `--sem-ia-realista` só se o
  vídeo usar apenas as cenas desenhadas por código (claramente não realistas).
- Categoria Entretenimento, idioma pt-BR, não é conteúdo infantil.

### Riscos e limites
- **Cota:** 10.000 unidades por dia; cada envio custa cerca de 1.600, ou seja, uns 6 envios por dia. Sobra para 1 por dia.
- **Projeto não verificado:** a documentação do Google é contraditória sobre isso. Uma página diz que vídeos enviados por
  projetos não auditados ficam **travados como privados**. Faça o teste com 1 vídeo. Se ficar travado, as saídas são
  pedir a auditoria do projeto (formulário de conformidade da API do YouTube) ou agendar pelo YouTube Studio.
- Se você mudar a senha do Google, o token pode expirar. É só apagar `credenciais/token_youtube.json` e autorizar de novo.

## TikTok
- A API oficial (Content Posting API) exige **app aprovado + auditoria**. Sem auditoria, só posta em **conta privada**, para
  no máximo 5 usuários por dia, e o que for postado continua privado mesmo depois da aprovação. Para um criador individual, não compensa.
- **Recomendação:** TikTok Studio (agendamento nativo, grátis) ou um agendador que já seja parceiro auditado do TikTok.
- Ao postar, ative **"Conteúdo gerado por IA"** nas opções avançadas. Muitos agendadores não têm essa opção; nesses casos,
  confira no app depois de publicado.
- Poste sempre a **versão longa** (acima de 1 minuto) para contar no Programa de Recompensas do Criador.

## Instagram (Reels)
- A API de publicação da Meta exige: conta **profissional** (criador ou empresa) ligada a uma **Página do Facebook**, um app na
  Meta for Developers com a permissão `instagram_content_publish`, e o vídeo hospedado numa **URL pública**. Dá para
  automatizar, mas é a configuração mais trabalhosa das três.
- **Recomendação:** Meta Business Suite (grátis, agenda Reels) ou um agendador pago.
- Ative o rótulo **"Informações de IA"** quando houver imagens realistas geradas por IA.

## Agendadores pagos (para quando automatizar tudo)
- **Metricool:** plano grátis com 20 posts por mês (não cobre 3 redes × 30 dias). O plano pago Starter custava cerca de
  € 16 a 20 por mês em novembro de 2026, segundo análises de terceiros. Confira no site.
- **mLabs:** brasileira, cobra em reais, suporte em português. Confira se o plano inclui TikTok e YouTube.
- Antes de pagar, confirme no teste grátis: (1) agenda **YouTube Shorts**, Reels e TikTok; (2) permite marcar conteúdo de IA.

## Riscos gerais das plataformas (leia com atenção)
| Risco | Como evitar |
|---|---|
| **Conteúdo inautêntico ou em massa** (YouTube corta o canal inteiro da monetização) | 1 vídeo por dia, história original, revisão humana, imagens próprias de cada história antes de pedir a monetização |
| **Rótulo de IA ausente** (pode remover o vídeo ou suspender a monetização) | Marque sempre que houver imagem ou voz realista de IA. A descrição já traz o aviso "Narração e imagens geradas com IA" |
| **Ficção confundida com fato** | A linha A e a C dizem "conto de ficção" na descrição. A linha B traz fontes. Nunca apresente um conto como notícia real |
| **Automação não oficial** (robôs que clicam no navegador, apps "piratas" de postagem) | Use só APIs oficiais ou agendadores parceiros. Bots violam os termos e são causa comum de banimento |
| **Marca d'água de outra plataforma** (o Instagram reduz o alcance de vídeos com marca do TikTok) | Os arquivos gerados não têm marca d'água. Poste sempre o .mp4 original, nunca o baixado de outra rede |
| **Música com direitos autorais** | A trilha é sintetizada. Se usar música, use as bibliotecas oficiais de cada app |
| **Segurança da conta** | Verificação em 2 etapas nas 3 contas; nunca compartilhe tokens e chaves |
