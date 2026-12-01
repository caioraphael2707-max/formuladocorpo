# Fábrica de vídeos curtos (pt-BR)

Pipeline que transforma um roteiro em JSON num vídeo vertical 1080x1920 (.mp4) pronto para
YouTube Shorts, Reels e TikTok, sem edição manual: **roteiro → voz → cenas → legendas → trilha → mp4**.

```bash
bash baixar_modelos.sh                     # 1x: baixa a voz (Kokoro, ~120 MB)
pip install -r requirements.txt
python pipeline/produzir.py roteiros/01_farol.json   # partes 1 e 2 (curta + longa) + textos de postagem em saida/pacotes/01_farol/
```

## Mapa do projeto

| Documento | Conteúdo |
|---|---|
| [docs/01-regras-e-expectativas.md](docs/01-regras-e-expectativas.md) | Regras de monetização checadas (YouTube 2027, TikTok, Instagram) e expectativas honestas |
| [docs/02-canal.md](docs/02-canal.md) | Identidade do canal **Arquivo Impossível** e as 3 linhas para testar em 2 semanas |
| [docs/03-roteiros.md](docs/03-roteiros.md) | As 10 histórias em **Parte 1 + Parte 2** (curta 30 a 45 s + longa acima de 1 min) em texto corrido |
| [docs/04-fluxo-de-producao.md](docs/04-fluxo-de-producao.md) | Rotina diária e onde encaixar voz, imagem e vídeo de IA |
| [docs/05-postagem-automatica.md](docs/05-postagem-automatica.md) | Envio automático (API do YouTube), agendadores, configuração e riscos |
| [docs/06-monetizacao.md](docs/06-monetizacao.md) | Afiliados, publis e produto próprio no Brasil |
| [calendario/calendario_30_dias.md](calendario/calendario_30_dias.md) | 30 dias de postagem (+ planilha `.csv` com legendas e colunas de métricas) |

| Script | Para que serve |
|---|---|
| `pipeline/produzir.py` | Gera em lote os vídeos (curta + longa) e o `postagem.txt` de cada um |
| `pipeline/gerar_video.py` | Gera um vídeo a partir de um roteiro |
| `pipeline/gerar_imagens.py` | Lista os prompts de imagem (`--exportar`) ou gera pela API da OpenAI (`--openai`) |
| `pipeline/publicar_youtube.py` | Envia e agenda no YouTube pela API oficial |
| `pipeline/compilar.py` | Junta as versões longas num vídeo de YouTube com capítulos |
| `roteiros/fonte_roteiros.py` | Fonte editável dos roteiros (gera os `.json`) |
| `calendario/gerar_calendario.py` | Gera o calendário a partir de uma data de início |

## 1. Diagnóstico do ambiente (o que existe e o que falta)

> Atenção: este diagnóstico foi feito no **container na nuvem** do Claude Code, não no seu computador.
> Para rodar na sua máquina, instale o mesmo que está em "Como rodar no seu computador".

| Item | Situação | Observação |
|---|---|---|
| ffmpeg 6.1 (libx264 + AAC) | ✅ instalado | Renderização final e áudio |
| Python 3.13 + Pillow + numpy | ✅ instalado | Cenas, legendas, trilha |
| Voz (TTS) em português | ✅ **instalado por mim**: Kokoro v1.0 (offline, sem GPU) | Vozes pt-BR: `pm_alex`, `pm_santa` (masc.), `pf_dora` (fem.). Qualidade boa para um modelo grátis, mas abaixo do ElevenLabs. |
| TTS online grátis (Edge TTS, Google) | ❌ bloqueado pela rede deste ambiente | Funciona no seu computador (`pip install edge-tts`, voz `pt-BR-AntonioNeural`) |
| Geração de imagens por IA | ❌ não disponível aqui | Sem GPU e sem chave de API. Foi substituída por **cenas procedurais** (silhuetas animadas desenhadas por código). |
| Geração de vídeo por IA | ❌ não disponível aqui | Exige serviço pago (veja abaixo) |
| Transcrição (Whisper) | ❌ bloqueado (download do modelo) | Por isso o tempo das legendas é **estimado** pela fala, não medido. Fica bom, mas pode errar por alguns décimos. |
| Envio para as plataformas | ⚠️ precisa das suas contas e chaves | Detalhado no passo 5 |
| GPU | ❌ não tem | Render em CPU: cerca de 4 min por vídeo de 30 s |

### O que eu recomendo contratar ou instalar (por prioridade)

1. **Imagens por IA** (maior salto de qualidade): o roteiro já traz um `prompt_imagem` por cena.
   Gere as imagens e coloque o caminho no campo `imagem` da cena. O pipeline aplica câmera, luz,
   granulação e legendas sozinho. Opções: Midjourney (~US$ 10/mês, sem API oficial), Leonardo.ai
   (tem plano grátis e API), API do Google Imagen ou da OpenAI (pago por imagem, dá para automatizar 100%).
2. **Voz premium** (opcional): ElevenLabs (~US$ 5–22/mês) tem vozes pt-BR mais naturais e emotivas.
   Em teste, a voz grátis do Kokoro resolve.
3. **Vídeo por IA** (opcional, caro): Kling, Runway, Veo ou Hailuo para animar 1 ou 2 cenas-chave por vídeo.
   Não é necessário para começar.

## Estrutura

```
pipeline/
  gerar_video.py   # orquestra tudo e chama o ffmpeg
  voz.py           # Kokoro TTS (com cache) + tempo estimado de cada palavra
  cenas.py         # cenas procedurais + suporte a imagem externa (IA)
  cenas_extra.py   # espaço, cidade, floresta, corredor/biblioteca
  legendas.py      # legenda palavra a palavra com destaque
  audio.py         # trilha ambiente e efeitos sintetizados (sem direitos autorais)
roteiros/          # 1 JSON por vídeo (versões "curta" e "longa")
assets/fonts/      # Anton (licença OFL, livre para uso comercial)
models/            # modelos de voz (não versionados; use baixar_modelos.sh)
saida/             # vídeos gerados (não versionados)
```

## Formato do roteiro

```json
{
  "titulo": "...", "selo": "Arquivo Impossível", "voz": "pm_alex", "velocidade": 1.08, "humor": "misterio",
  "versoes": {
    "curta": [
      {"fala": "Frase narrada.", "tipo": "farol", "camera": "aproxima", "efeito": "impacto",
       "imagem": "imagens/cena1.png", "prompt_imagem": "prompt para gerar a imagem"}
    ],
    "longa": [ ... ]
  }
}
```

- `tipo`: cena procedural (`farol`, `barco`, `escada`, `janela`, `tempestade`, `espaco`, `cidade`, `floresta`, `corredor`).
  É ignorado se existir a imagem de IA da cena (ver `gerar_imagens.py`) ou se `imagem` for informado.
- `camera`: `aproxima`, `afasta`, `sobe`, `desce`, `lateral`.
- `efeito`: `impacto` (boom + clarão, para viradas) ou `whoosh` (transição).
- `humor` da trilha: `misterio`, `terror`, `fantasia`, `scifi`.

## Como rodar no seu computador

Requisitos: Python 3.10+ e ffmpeg (Windows: `winget install ffmpeg`; Mac: `brew install ffmpeg`).

```bash
pip install -r requirements.txt
bash baixar_modelos.sh
python pipeline/gerar_video.py roteiros/00_teste_farol.json
```
