#!/usr/bin/env python3
"""Registra el tema terminal 'Alia' en Orca y alinea fuente/tamaño con Ghostty.

Fuente de verdad: ~/Workspace/dotfiles/ghostty/themes/alia + ghostty/base
Idempotente: re-ejecutarlo no duplica el tema (byId).
"""
import json, os, shutil, sys, datetime, re

# --- Paleta Alia (espejo de dotfiles/ghostty/themes/alia) ---
ALIA = {
    "background": "#0F1117",
    "foreground": "#C8CCD8",
    "cursor": "#B62EB2",
    "cursorAccent": "#0F1117",
    "selectionBackground": "#33243D",
    "selectionForeground": "#F2F4FA",
    "black": "#1A1D26",
    "red": "#F2557B",
    "green": "#A6E32D",
    "yellow": "#FC951E",
    "blue": "#7AA2F7",
    "magenta": "#B62EB2",
    "cyan": "#67D9F0",
    "white": "#C8CCD8",
    "brightBlack": "#4A5062",
    "brightRed": "#FF7A9C",
    "brightGreen": "#C3F55C",
    "brightYellow": "#FFC14D",
    "brightBlue": "#A6C1FF",
    "brightMagenta": "#E86FE0",
    "brightCyan": "#9AE9FA",
    "brightWhite": "#F2F4FA",
}

THEME = {
    "id": "custom:alia",
    "name": "Alia",
    "source": "custom",
    "mode": "dark",
    "sourceLabel": "dotfiles/ghostty/themes/alia",
    "importedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "terminal": ALIA,
}

# --- Valores heredados de ghostty/base ---
BASE = {
    "terminalFontFamily": "JetBrainsMono Nerd Font",
    "terminalFontSize": 13,
    "terminalCursorStyle": "block",
    "terminalCursorBlink": False,
    "terminalLigatures": "auto",
    "terminalThemeDark": "Alia",
    "terminalDividerColorDark": "#33243D",
    "terminalMouseHideWhileTyping": True,
    "terminalActivePaneOpacity": 1,
    "terminalInactivePaneOpacity": 0.88,
    "windowBackgroundBlur": False,
    "terminalUseSeparateLightTheme": False,
}

# Orca guarda su perfil en rutas distintas por plataforma.
CANDIDATES = [
    '~/.config/orca/profiles/local-default/orca-data.json',                      # Linux
    '~/Library/Application Support/orca/profiles/local-default/orca-data.json',  # macOS
]
path = next((p for p in map(os.path.expanduser, CANDIDATES) if os.path.exists(p)), None)
if not path:
    print("SKIP: no se encontro orca-data.json en:", CANDIDATES); sys.exit(0)

# GUARD: Orca reescribe orca-data.json al guardar su estado y revierte en
# silencio lo que escribamos aqui. Si esta corriendo, abortar.
if os.environ.get('ORCA_APPLY_FORCE') != '1':
    import subprocess
    pat = 'Orca' if sys.platform == 'darwin' else 'orca-ide'
    r = subprocess.run(['pgrep', '-f', pat], capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        print("ABORT: Orca esta corriendo — cerralo primero o el cambio se revierte.")
        print("       (ORCA_APPLY_FORCE=1 para saltarse este guard)")
        sys.exit(1)

stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
shutil.copy2(path, f"{path}.bak.alia-{stamp}")

d = json.load(open(path))
s = d.setdefault('settings', {})

themes = [t for t in s.get('terminalCustomThemes', [])
          if isinstance(t, dict) and t.get('id') != 'custom:alia']
themes.append(THEME)
s['terminalCustomThemes'] = themes

changed = {}
for k, v in BASE.items():
    if s.get(k) != v:
        changed[k] = (s.get(k), v)
        s[k] = v

json.dump(d, open(path, 'w'), indent=2)

print(f"backup: {os.path.basename(path)}.bak.alia-{stamp}")
print(f"custom themes: {[t['name'] for t in s['terminalCustomThemes']]}")
for k, (old, new) in changed.items():
    print(f"  {k}: {old!r} -> {new!r}")
if not changed:
    print("  (settings ya alineados)")
