#!/usr/bin/env bash
# Axion Sites — prepara o ambiente de design/desenvolvimento.
# Idempotente: pode ser executado em toda sessão nova (o container é efêmero).
#  - Instala o Playwright CLI (global) se faltar
#  - Baixa a biblioteca de referências Awesome Design (DESIGN.md) numa versão fixada
# As skills (design, SEO, animação, testes) já ficam
# versionadas em .claude/skills/ e não precisam ser reinstaladas.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REFS_DIR="$ROOT/.design-refs/awesome-design-md"
REFS_COMMIT="2f5d1079d7401716c2fc6f49a7fa4e0974c28e61"

echo "› Node $(node -v) / npm $(npm -v)"

if ! command -v playwright-cli >/dev/null 2>&1; then
  echo "› Instalando @playwright/cli…"
  npm install -g @playwright/cli@latest >/dev/null
fi
echo "› playwright-cli $(playwright-cli --version)"

if [ ! -d "$REFS_DIR/.git" ]; then
  echo "› Baixando Awesome Design (DESIGN.md)…"
  mkdir -p "$(dirname "$REFS_DIR")"
  git clone -q https://github.com/VoltAgent/awesome-design-md.git "$REFS_DIR"
fi
git -C "$REFS_DIR" -c advice.detachedHead=false checkout -q "$REFS_COMMIT" 2>/dev/null || \
  echo "  (aviso: commit fixado indisponível; usando o que já foi baixado)"
echo "› Referências: $(ls "$REFS_DIR"/design-md/*/DESIGN.md | wc -l) DESIGN.md em .design-refs/"

for s in web-design-guidelines image-to-code playwright-cli \
  site-architecture schema seo-audit on-page ai-seo seo-local \
  gsap-core gsap-timeline gsap-scrolltrigger gsap-performance \
  micro-interaction page-transition-animation 60fps-animation accessible-animation; do
  [ -f "$ROOT/.claude/skills/$s/SKILL.md" ] && echo "› skill ok: $s" || echo "✗ skill ausente: $s"
done
