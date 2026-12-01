# Fábrica de vídeos curtos (pt-BR)

Pipeline que transforma um roteiro em JSON num vídeo vertical 1080x1920 (.mp4) pronto para
YouTube Shorts, Reels e TikTok, sem edição manual: **roteiro → voz → cenas → legendas → trilha → mp4**.

```bash
bash baixar_modelos.sh                     # 1x: baixa a voz (Kokoro, ~120 MB)
pip install -r requirements.txt
python pipeline/gerar_video.py roteiros/00_teste_farol.json   # gera saida/00_teste_farol_curta.mp4
```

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
  voz.py           # Kokoro TTS + tempo estimado de cada palavra
  cenas.py         # cenas procedurais + suporte a imagem externa (IA)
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

- `tipo`: cena procedural (`farol`, `barco`, `escada`, `janela`, `tempestade`). É ignorado se `imagem` existir.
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
