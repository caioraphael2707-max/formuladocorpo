# Fluxo de produção (do roteiro ao .mp4)

```
roteiro (JSON) ──► voz (Kokoro) ──► cenas (IA ou procedurais) ──► legendas ──► trilha + efeitos ──► ffmpeg ──► .mp4 1080x1920
```

## Rotina diária (cerca de 15 a 20 min do seu tempo)

| Passo | Quem faz | Comando ou ação |
|---|---|---|
| 1. Roteiro | Claude escreve, **você revisa** | Peça "escreva o roteiro da ideia #11" e confira se a história é nova e se os fatos batem (linha B) |
| 2. Imagens (opcional, recomendado) | Ferramenta de IA | `python pipeline/gerar_imagens.py --exportar` lista os prompts; ou `--openai` gera sozinho |
| 3. Vídeos | Automático | `python pipeline/produzir.py roteiros/11_*.json` gera curta + longa + `postagem.txt` |
| 4. Conferir | **Você** | Assista ao vídeo inteiro uma vez: pronúncia, legenda, final |
| 5. Postar ou agendar | Automático ou semi | Ver `docs/05-postagem-automatica.md` |
| 6. Métricas | **Você** (2 min) | Anote retenção, compartilhamentos e seguidores na planilha do calendário |

Uma vez por semana: `python pipeline/compilar.py --todos --nome vol1` gera o vídeo longo do YouTube com capítulos.

## Onde entram as ferramentas externas

| Etapa | Grátis (já funciona) | Pago (melhor) | Como encaixar |
|---|---|---|---|
| Voz | Kokoro offline (`pm_alex`) | ElevenLabs (vozes pt-BR mais expressivas) | Gere o áudio de cada `fala`, salve como WAV e troque a função `_sintetizar` em `pipeline/voz.py` pela chamada da API. Posso fazer essa integração quando você tiver a chave. |
| Imagens | Cenas procedurais (silhuetas animadas) | OpenAI Images, Leonardo.ai, Midjourney, Gemini | Salve cada imagem com o nome que o `prompts.csv` indica. O vídeo passa a usá-la sozinho, com movimento de câmera, luz e granulação. |
| Vídeo IA | — | Kling, Runway, Veo, Hailuo | Para 1 ou 2 cenas-chave por vídeo (a virada). Hoje o pipeline aceita imagem; para aceitar um clipe de vídeo por cena, é uma extensão pequena. Me peça quando for usar. |
| Música | Trilha sintetizada (sem direitos autorais) | Biblioteca de Áudio do YouTube, músicas comerciais do TikTok/IG | A trilha própria já sai mixada. Se adicionar música do app, baixe o volume da trilha em `audio.mixar` (`volume_trilha`). |

### Custos de referência (confira os preços atuais antes de assinar)
- Começar **de graça** é possível: voz Kokoro + cenas procedurais + agendadores nativos das plataformas.
- Imagens por IA: os roteiros pedem cerca de 10 imagens por vídeo curto (237 imagens únicas para os 10 roteiros, contando as versões longas). Teste o custo com 1 roteiro antes.

## Tempo de render
Em CPU, sem placa de vídeo: cerca de 4 min por vídeo curto e 8 min por vídeo longo. Num computador comum com 8 núcleos,
`--paralelo 3` faz os 2 vídeos do dia em uns 10 minutos.

## Por que o pipeline não "aperta um botão e posta 50 vídeos"
Daria para fazer, mas é exatamente o padrão que o YouTube corta por "conteúdo inautêntico" e que o TikTok não paga.
O desenho aqui é **1 história original por dia, com revisão humana**, que é a parte que nenhuma automação deve pular.
