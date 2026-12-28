#!/bin/bash
# Builds the PDFs of the AI Resources user guides (English, Deutsch, Français) from their .md files.
#
#   tools/build-guide-pdfs.sh            all guides below
#   tools/build-guide-pdfs.sh <file.md>  one guide (the PDF is written next to it)
#
# Needs pandoc 3 (not 2.9: it changes the table layout) and xelatex with the DejaVu fonts and the
# graphicx and rotating packages. Recipe of the existing PDFs, checked 2026-12-17 by rebuilding the old
# texts: DejaVu Sans, Letter, margin 1.2in for the setup guide and 1in for the others. A guide with an
# image alone in its paragraph (the ChatGPT/Claude comparison) gets that image and the line after it on a
# landscape page of its own (tools/landscape.lua). Links to other guides (.md) become links to their PDFs
# (tools/pdf-links.lua).
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
filter="$root/tools/landscape.lua"

margin_for() {
  case "$(basename "$1")" in
    cloud-ai-server-setup-guide*) echo 1.2in ;;
    *) echo 1in ;;
  esac
}

build() {
  local md="$1" dir base pdf margin extra=()
  dir="$(cd "$(dirname "$md")" && pwd)"; base="$(basename "$md")"; pdf="${base%.md}.pdf"; margin="$(margin_for "$md")"
  grep -q '^!\[' "$md" && extra=(--lua-filter="$filter" -V header-includes='\usepackage{graphicx}\usepackage{rotating}')
  (cd "$dir" && pandoc "$base" -o "$pdf" --pdf-engine=xelatex -V mainfont="DejaVu Sans" \
     -V geometry:margin="$margin" -V papersize=letter -V colorlinks=true -V linkcolor=NavyBlue -V urlcolor=NavyBlue \
     -V header-includes='\makeatletter\newcommand{\guidelink}[2]{\hyper@linkurl{#2}{#1}}\makeatother' \
     --lua-filter="$root/tools/pdf-links.lua" "${extra[@]}")
  echo "built $dir/$pdf (margin $margin)"
}

if [ $# -gt 0 ]; then
  for md in "$@"; do build "$md"; done
  exit 0
fi
for d in "English/AI_Resources" "Deutsch/KI_Ressourcen" "Français/Ressources_IA"; do
  for g in alarm-service-user-guide chatgpt-claude-vs-aragon-satellite cloud-ai-server-setup-guide gmail-setup-guide \
           pushover-setup-guide routines-user-guide system-mcp-user-guide; do
    for md in "$root/$d/$g.md" "$root/$d/$g".??.md; do [ -f "$md" ] && build "$md"; done
  done
done
