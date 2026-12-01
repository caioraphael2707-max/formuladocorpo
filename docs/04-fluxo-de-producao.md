# Fluxo de produção (do roteiro ao .mp4)

```
roteiro (JSON) ──► voz (Kokoro) ──► cenas (IA ou procedurais) ──► legendas ──► trilha + efeitos ──► ffmpeg ──► .mp4 1080x1920
```

## Rotina diária (cerca de 15 a 20 min do seu tempo)

| Passo | Quem faz | Comando ou ação |
|---|---|---|
| 1. Roteiro | Claude escreve, **você revisa** | Peça "escreva o roteiro da ideia #11" e confira se a história é nova e se os fatos batem (linha B) |
| 2. Imagens (opcional, recomendado) | Ferramenta de IA | `python pipeline/gerar_imagens.py --exportar` lista os prompts; ou `--openai` gera sozinho |
| 3. Vídeos | Automático | `python pipeline/produzir.py roteiros/11_*.json` gera a Parte 1 e a Parte 2 (mais de 1 min cada) + `postagem.txt` |
| 4. Conferir | **Você** | Assista ao vídeo inteiro uma vez: pronúncia, legenda, final |
| 5. Postar ou agendar | Automático ou semi | Ver `docs/05-postagem-automatica.md` |
| 6. Métricas | **Você** (2 min) | Anote retenção, compartilhamentos e seguidores na planilha do calendário |

Uma vez por semana: `python pipeline/compilar.py --todos --nome vol1` gera o vídeo longo do YouTube com capítulos.

## Onde entram as ferramentas externas

| Etapa | Grátis (já funciona) | Pago (melhor) | Como encaixar |
|---|---|---|---|
| Voz | **Microsoft Azure** (plano grátis F0, 500 mil caracteres/mês; em uso) ou Kokoro offline | ElevenLabs (mais expressiva) | Já integrado em `pipeline/voz.py`: o motor é escolhido pelo nome da voz. No seu computador, defina `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION=eastus`. |
| Imagens | Cenas procedurais (silhuetas animadas) | OpenAI Images, Leonardo.ai, Midjourney, Gemini | Salve cada imagem com o nome que o `prompts.csv` indica. O vídeo passa a usá-la sozinho, com movimento de câmera, luz e granulação. |
| Vídeo IA | — | Kling, Runway, Veo, Hailuo | Para 1 ou 2 cenas-chave por vídeo (a virada). Hoje o pipeline aceita imagem; para aceitar um clipe de vídeo por cena, é uma extensão pequena. Me peça quando for usar. |
| Música | Trilha sintetizada (sem direitos autorais) | Biblioteca de Áudio do YouTube, músicas comerciais do TikTok/IG | A trilha própria já sai mixada. Se adicionar música do app, baixe o volume da trilha em `audio.mixar` (`volume_trilha`). |

### Custos de referência (confira os preços atuais antes de assinar)
- Começar **de graça** é possível: voz Azure (plano grátis) + cenas procedurais + agendadores nativos das plataformas.
- Imagens por IA: cada parte pede de 15 a 19 imagens (cerca de 350 imagens únicas para as 10 histórias). Teste o custo com 1 história antes.

## Tempo de render
Em CPU, sem placa de vídeo: cerca de 8 min por parte de 1 minuto. Num computador comum com 8 núcleos,
`--paralelo 2` faz as 2 partes de uma história em uns 10 minutos.

## Por que o pipeline não "aperta um botão e posta 50 vídeos"
Daria para fazer, mas é exatamente o padrão que o YouTube corta por "conteúdo inautêntico" e que o TikTok não paga.
O desenho aqui é **1 história original por dia, com revisão humana**, que é a parte que nenhuma automação deve pular.
