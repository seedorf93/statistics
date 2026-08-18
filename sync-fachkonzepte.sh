#!/usr/bin/env bash
# =============================================================================
# Fachkonzepte -> CIG-Repo synchronisieren
# =============================================================================
# Kompiliert liquiditaetsrisiko.tex und var.tex (Arbeitskopien in diesem Repo)
# und kopiert tex+pdf in die Auslieferungsorte im CIG-Repo:
#   4_Documentation/specs/liquiditaetsrisiko/   4_Documentation/specs/var/
#
# Committet NICHT selbst — am Ende steht der git-status des Zielrepos, der
# Commit bleibt eine bewusste Entscheidung.
#
# Aufruf:  ./sync-fachkonzepte.sh
# Ziel-Repo ueberschreibbar:  CIG_REPO=/pfad/zum/worktree ./sync-fachkonzepte.sh
# =============================================================================
set -euo pipefail
cd "$(dirname "$0")"

CIG_REPO="${CIG_REPO:-/c/cig-liq-stress}"
SPECS="$CIG_REPO/4_Documentation/specs"
[ -d "$SPECS" ] || { echo "FEHLER: $SPECS existiert nicht (CIG_REPO setzen?)"; exit 1; }

build() {
    local f="$1"
    echo "==> kompiliere $f"
    if command -v latexmk >/dev/null 2>&1; then
        latexmk -pdf -interaction=nonstopmode -halt-on-error "$f" >/dev/null
    else
        pdflatex -interaction=nonstopmode -halt-on-error "$f" >/dev/null
        pdflatex -interaction=nonstopmode -halt-on-error "$f" >/dev/null
    fi
}

build liquiditaetsrisiko.tex
build var.tex

cp liquiditaetsrisiko.tex liquiditaetsrisiko.pdf "$SPECS/liquiditaetsrisiko/"
cp var.tex var.pdf "$SPECS/var/"
echo "==> kopiert nach $SPECS/{liquiditaetsrisiko,var}/"

echo "==> git-status im Zielrepo:"
git -C "$CIG_REPO" status --short -- 4_Documentation/specs/ || true
echo "Fertig. Commit im CIG-Repo nicht vergessen (Branch + PR wie ueblich)."
