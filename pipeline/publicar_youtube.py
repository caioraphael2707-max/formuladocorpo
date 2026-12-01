"""Envia e agenda vídeos no YouTube pela API oficial (YouTube Data API v3).

Pré-requisitos (uma vez; passo a passo em docs/05-postagem-automatica.md):
  1. Projeto no Google Cloud com a "YouTube Data API v3" ativada.
  2. Tela de consentimento OAuth + credencial do tipo "App para computador".
     Baixe o JSON e salve em  credenciais/client_secret.json  (essa pasta não vai para o git).
  3. pip install google-api-python-client google-auth-oauthlib

Uso:
  python pipeline/publicar_youtube.py roteiros/01_farol.json --parte 1 --quando "2026-12-07 19:30"
  python pipeline/publicar_youtube.py roteiros/01_farol.json --parte 2 --quando "2026-12-08 19:30"
  python pipeline/publicar_youtube.py roteiros/01_farol.json --teste   # só mostra o que seria enviado

O vídeo sobe como PRIVADO com publicação agendada (horário de Brasília). Na 1ª execução,
abre o navegador para você autorizar o canal; o token fica em credenciais/token_youtube.json.

Limites e riscos:
  - Cota padrão da API: 10.000 unidades/dia; cada envio custa ~1.600, ou seja, ~6 envios por dia.
  - Projetos não verificados podem ter os vídeos travados como privados até passarem por uma
    auditoria do Google. Teste com 1 vídeo antes de automatizar tudo.
  - Nunca compartilhe o client_secret.json nem o token.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CRED = RAIZ / "credenciais"
ESCOPOS = ["https://www.googleapis.com/auth/youtube.upload"]
BRASILIA = timezone(timedelta(hours=-3))


def autenticar():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    token = CRED / "token_youtube.json"
    creds = Credentials.from_authorized_user_file(str(token), ESCOPOS) if token.exists() else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            fluxo = InstalledAppFlow.from_client_secrets_file(str(CRED / "client_secret.json"), ESCOPOS)
            creds = fluxo.run_local_server(port=0)
        token.write_text(creds.to_json())
    return build("youtube", "v3", credentials=creds)


def montar_corpo(r: dict, quando: datetime | None, sintetico: bool, parte: int = 1) -> dict:
    p = r["post"].get(f"parte{parte}", r["post"])
    titulo = f"{p['titulo']} #shorts"
    if len(titulo) > 100:
        titulo = p["titulo"][:100]
    status = {
        "privacyStatus": "private",
        "selfDeclaredMadeForKids": False,
        "containsSyntheticMedia": sintetico,
    }
    if quando:
        status["publishAt"] = quando.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    return {
        "snippet": {
            "title": titulo,
            "description": f"{p['descricao']}\n\n{' '.join(p['hashtags'])} #shorts",
            "tags": [h.lstrip("#") for h in p["hashtags"]],
            "categoryId": "24",  # Entretenimento
            "defaultLanguage": "pt-BR",
            "defaultAudioLanguage": "pt-BR",
        },
        "status": status,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro", type=Path)
    ap.add_argument("--parte", type=int, default=1, choices=[1, 2])
    ap.add_argument("--video", type=Path, help="padrão: saida/pacotes/<id>/<id>_parte<N>_curta.mp4")
    ap.add_argument("--quando", help='"AAAA-MM-DD HH:MM" no horário de Brasília')
    ap.add_argument("--sem-ia-realista", action="store_true",
                    help="não marcar 'conteúdo sintético' (só se as imagens forem claramente não realistas)")
    ap.add_argument("--teste", action="store_true")
    a = ap.parse_args()

    r = json.loads(a.roteiro.read_text(encoding="utf-8"))
    video = a.video or RAIZ / "saida" / "pacotes" / r["id"] / f"{r['id']}_parte{a.parte}_curta.mp4"
    quando = datetime.strptime(a.quando, "%Y-%m-%d %H:%M").replace(tzinfo=BRASILIA) if a.quando else None
    corpo = montar_corpo(r, quando, not a.sem_ia_realista, a.parte)
    if a.teste:
        print(json.dumps(corpo, ensure_ascii=False, indent=2))
        print("vídeo:", video, "(existe)" if video.exists() else "(NÃO ENCONTRADO)")
        return
    from googleapiclient.http import MediaFileUpload
    yt = autenticar()
    req = yt.videos().insert(part="snippet,status", body=corpo,
                             media_body=MediaFileUpload(str(video), chunksize=8 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        estado, resp = req.next_chunk()
        if estado:
            print(f"enviando... {int(estado.progress() * 100)}%")
    print(f"ok: https://youtu.be/{resp['id']} (status: {resp['status'].get('privacyStatus')}, "
          f"publica em: {resp['status'].get('publishAt', 'manual')})")


if __name__ == "__main__":
    main()
