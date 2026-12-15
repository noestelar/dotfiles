# Ghostty + Orca — apariencia compartida

Fuente única de verdad para el look de la terminal en **Linux, macOS y Orca
(ambas plataformas)**.

## Estructura

| Archivo | Rol |
|---|---|
| `base` | **Todo lo visual y de comportamiento.** Solo claves válidas en toda plataforma. |
| `themes/alia` | Paleta Alia: near-black azulado `#0F1117`, acento magenta `#B62EB2`, secundario cyan `#67D9F0`. |
| `shaders/cursor_warp.glsl` | Estela magenta→cyan del cursor. |
| `os/linux` | Overlay Linux: solo keybinds ctrl + `font-thicken=false`. |
| `os/darwin` | Overlay macOS: solo keybinds super + claves `macos-*`. |
| `orca-apply-alia-theme.py` | Aplica la misma paleta/fuente a Orca (que NO lee Ghostty). |

Los dos overlays empiezan con `config-file = ?base` y terminan con
`config-file = ?local` (override por máquina, no versionado).

**Regla dura:** nada visual se declara en `os/*`. Si una clave sirve en ambas
plataformas, va en `base`. Duplicarla en un overlay es como se produjo el drift
que hubo que arreglar (macOS quedó standalone con 79 líneas repetidas).

## Despliegue

Symlinks a `~/.config/ghostty/`:

```bash
ln -sfn ~/Workspace/personal/dotfiles/ghostty/base    ~/.config/ghostty/base
ln -sfn ~/Workspace/personal/dotfiles/ghostty/themes  ~/.config/ghostty/themes
ln -sfn ~/Workspace/personal/dotfiles/ghostty/shaders ~/.config/ghostty/shaders
ln -sfn ~/Workspace/personal/dotfiles/ghostty/os      ~/.config/ghostty/os
# Linux
ln -sfn ~/Workspace/personal/dotfiles/ghostty/os/linux  ~/.config/ghostty/config
# macOS
ln -sfn ~/Workspace/personal/dotfiles/ghostty/os/darwin ~/.config/ghostty/config
```

## ⚠️ Trampa de macOS — config huérfano que gana

Ghostty en macOS lee **primero**:

```
~/Library/Application Support/com.mitchellh.ghostty/config.ghostty
```

Ese archivo tiene prioridad sobre `~/.config/ghostty/config` y **hace que el
repo entero se ignore en silencio**. Fue la causa real de que el Mac se viera
distinto: tenía `background=#000000` (negro puro), `background-opacity=0.85`,
`background-blur=16`, `font-size=16` y ningún `theme`.

Si el Mac vuelve a verse distinto, revisa ESO antes que cualquier otra cosa:

```bash
ls -la ~/Library/Application\ Support/com.mitchellh.ghostty/
```

No debe existir `config.ghostty`. (Los `.ORPHAN.bak.*` son inertes.)

## Orca no hereda de Ghostty

Orca es Electron y guarda su propia config; **ignora por completo** los
archivos de Ghostty. Por eso existe `orca-apply-alia-theme.py`, que escribe la
misma paleta y tipografía en el perfil de Orca:

```bash
python3 ghostty/orca-apply-alia-theme.py
```

- Idempotente: se puede correr N veces sin duplicar el tema (dedupe por `id`).
- Hace backup con timestamp antes de escribir.
- Detecta la ruta del perfil por plataforma:
  - Linux → `~/.config/orca/profiles/local-default/orca-data.json`
  - macOS → `~/Library/Application Support/orca/profiles/local-default/orca-data.json`
- Registra el tema en `settings.terminalCustomThemes` con la forma que exige
  `normalizeTerminalCustomThemes`: `{id, name, source, mode, terminal:{...}}`.
  El `id` debe llevar prefijo de source (`custom:alia`), y sin colores usables
  la entrada se descarta en silencio.
- **Reinicia Orca** para que tome los cambios.

## Fuente

`JetBrainsMono Nerd Font` @ 13. Verificada presente en Linux (`fc-list`) y en
`~/Library/Fonts` del Mac. Ojo: en Orca el Mac tenía `JetBrains Mono` (sin los
glifos Nerd) — nombre parecido, fuente distinta; rompe los iconos de starship.
