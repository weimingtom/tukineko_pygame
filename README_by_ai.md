# NScripter Pygame

A Python/Pygame port of the NScripter visual novel game engine.

---

## Project Overview

NScripter is a visual novel engine widely used for Japanese adult games. This project ports its core logic to Python, using Pygame for rendering. Key features include:

- Script parsing and execution (`*define` / `*start` two-phase parsing)
- Text display and text windows
- Background, sprite, and character standing image rendering
- Buttons and selection branches
- Sound effect and music playback
- Save and load game state
- Global/local variable system
- Visual effects (shake, fade in/out, etc.)

---

## Requirements

| Dependency | Description |
|------------|-------------|
| Python 3.8+ | Runtime |
| pygame 2.0+ | Graphics and audio |
| numpy (optional) | surfarray pixel acceleration |

```bash
pip install pygame
```

---

## Directory Structure

```
py/
├── main.py                     # Program entry point
├── nswindow.py                 # Pygame window and main loop
├── commands/                   # NScripter command implementations
│   ├── __init__.py
│   ├── base.py                 # Command base classes (E/F/FE/SE/SF/SFE/VE/VFE)
│   ├── e_commands.py            # E commands: btn/btnwait/select/wait...
│   ├── f_commands.py            # F commands: game/intlimit/savenumber
│   ├── fe_commands.py           # FE commands: add/gosub/goto/if/save...
│   ├── se_commands.py           # SE commands: setcursor/setwindow...
│   ├── sf_commands.py           # SF commands: nsa/caption/ld/effect...
│   ├── sfe_commands.py          # SFE commands: getversion/windoweffect
│   ├── ve_commands.py           # VE commands: bg/lsp/ld/wave/mp3...
│   └── vfe_commands.py          # VFE commands: mesbox
├── entry/                      # Game data entries
│   ├── __init__.py
│   ├── nsbutton.py             # Button (NsButton)
│   ├── nscolor.py              # ARGB color (NsColor)
│   ├── nsdata.py               # Global game state (NsData)
│   ├── nseffect.py             # Effect definition (NsEffect)
│   ├── nsgosub.py              # Subroutine return point (NsGosub)
│   ├── nsselect.py            # Selection item (NsSelect)
│   ├── nsshell.py              # Character standing image (NsShell)
│   ├── nssprite.py             # Sprite (NsSprite)
│   └── nstext.py              # Text buffer (NsText)
├── file/                       # Archive file reading
│   ├── nsa_entry.py           # NSA archive entry
│   ├── nsa_file.py            # NSA archive reader
│   ├── sar_entry.py           # SAR archive entry
│   └── sar_file.py            # SAR archive reader
├── globals/                    # Global utilities
│   ├── nsthread.py            # NScripter thread wrapper
│   ├── nstimer.py             # Millisecond timer
│   ├── nsimagecache.py        # LRU image cache (max 4 images, thread-safe)
│   ├── nsimage.py             # Named image cache entry
│   ├── nsresource.py          # Resource loading (SAR/NSA/filesystem)
│   └── nsvaluestorage.py      # Save variable serialization
└── parser/                    # Script parser
    ├── __init__.py
    ├── nscripter.py           # NScripter core class (extends NSParser)
    └── nsparser.py            # Parser base class
```

---

## Core Module Details

### Entry Point and Main Loop

| File | Class/Function | Description |
|------|----------------|-------------|
| `main.py` | `main()` | Entry point, creates window and data, runs Pygame main loop |
| `nswindow.py` | `NsWindow` | Pygame window wrapper, contains render queue, font init, menus |

### Parser (parser/)

NScripter script execution proceeds in two phases:

1. `*define` phase: Initialize game configuration (load commands)
2. `*start` phase: Execute game script

| Class | Description |
|-------|-------------|
| `NSParser` | Parser base class, reads script byte stream, handles XOR decryption, dispatches commands |
| `NScripter` | Core executor, extends `NSParser`, holds `NsData`, runs in sub-thread |

Key methods:
- `goto_label(label)` — Jump to specified label
- `exec()` — Execute one script line
- `parse_args()` — Parse command line arguments
- `put_mess(text, is_line_cont)` — Output a line of text

### Command System (commands/)

All commands inherit from base classes in `commands/base.py`, organized into 8 series:

| Prefix | Base Class | Description |
|--------|-----------|-------------|
| `E` | `ECommand` | Execute commands (wait, jump, select, etc.) |
| `F` | `FCommand` | File/game commands |
| `FE` | `FECommand` | Flow execution (gosub/goto/if, etc.) |
| `SE` | `SECommand` | Setting execution (cursor, window, etc.) |
| `SF` | `SFCommand` | Setting flow (resource init, effects, etc.) |
| `SFE` | `SFECommand` | Setting flow execution |
| `VE` | `VECommand` | Visual execution (drawing, playback, etc.) |
| `VFE` | `VFECommand` | Visual flow execution |

Commands detect their target lines via `check(line)` and execute logic in `execute()`.

### Data Entries (entry/)

| Class | Description |
|-------|-------------|
| `NsData` | Global state: variables, labels, colors, buttons, sprites, history, etc. |
| `NsText` | Text buffer (line buffer, per-line color/attribute) |
| `NsColor` | ARGB color, converts to pygame color tuple |
| `NsButton` | Button region definition |
| `NsSelect` | Selection item (with label, line number, height) |
| `NsSprite` | Sprite (50 slots, image + coords + alpha + visibility) |
| `NsShell` | Character standing image (3 slots) |
| `NsGosub` | Subroutine return point (8-level stack) |
| `NsEffect` | Effect definition |

### Resources and Files (file/ + globals/)

| Class | Description |
|-------|-------------|
| `NsResource` | Unified resource loading (SAR > NSA > filesystem) |
| `SarFile` | SAR archive reader |
| `NsaFile` | NSA archive reader |
| `NsValueStorage` | Save variable serialization/deserialization |
| `NsImageCache` | LRU image cache (capacity 4, thread-safe) |
| `NsTimer` | Sub-thread timer (millisecond resolution) |

---

## Key Class APIs

### NsWindow

```python
class NsWindow:
    SCREEN_W, SCREEN_H = 640, 480       # Window size
    INTERNAL_W, INTERNAL_H = 1280, 960   # Internal render size

    def init(self, nd: NsData, path: str) -> None:
        """Initialize window, game data, and game path"""

    def request_render(self, mode: str) -> None:
        """Request render from sub-thread (mode: 'b' background or 'f' foreground)"""

    def process_render_request(self) -> None:
        """Called by main loop to drain the render queue"""

    def paint_b(self) -> None:
        """Draw background (bg/text window/sprites)"""

    def paint_f(self) -> None:
        """Draw foreground (button overlays, etc.)"""

    def newpage(self, wait_click: bool) -> None:
        """Start a new text page"""

    def wait(self, ms: int, click_cancel: bool) -> None:
        """Wait for a duration, optionally cancelable by click"""

    def put_mess(self, nt, mess, color, param_bool1, line_cont) -> None:
        """Output one line of text to the text window"""
```

### NsData

```python
class NsData:
    value_num: list[int]    # Numeric variables [0..4095]
    value_str: list[str]   # String variables [0..4095]
    text: NsText            # Text buffer
    text_color: NsColor     # Current text color
    gosub: list[NsGosub]   # Subroutine stack (8 levels)
    label: dict             # Label table
    sprite: list[NsSprite] # Sprite list (50 slots)
    shell: list[NsShell]   # Character images (3 slots)
    btn: list[NsButton]    # Button list
    select: list[NsSelect] # Selection items
    # ...

    def eval_num(self, s: str) -> int:
        """Evaluate: literal / %variable / alias"""

    def eval_str(self, s: str) -> str:
        """String evaluate: $variable / alias / constant"""

    def eval_color(self, s: str) -> NsColor:
        """Parse #RRGGBB color string"""

    def eval_boolean(self, s: str) -> bool:
        """Boolean evaluate"""
```

### NsValueStorage

```python
class NsValueStorage:
    @staticmethod
    def save_to_bytes(value_num, value_str, param1, param2) -> bytes:
        """Serialize variable range [param1, param2] to bytes"""

    @staticmethod
    def load_from_bytes(data, value_num, value_str, param1, param2) -> None:
        """Deserialize from bytes into variable range"""

    @staticmethod
    def save(stream, value_num, value_str, param1, param2) -> None:
        """Save to file stream"""

    @staticmethod
    def load(stream, value_num, value_str, param1, param2) -> None:
        """Load from file stream"""
```

### NsImageCache

```python
class NsImageCache:
    MAX_CACHE = 4  # Maximum cached images

    @classmethod
    def init(cls, screen) -> None:
        """Initialize (call from main thread)"""

    @classmethod
    def get(cls, name: str) -> pygame.Surface:
        """Get image from cache or load if not present"""

    @classmethod
    def set(cls, name: str) -> bool:
        """Add/set image into cache"""

    @classmethod
    def process_pending(cls) -> None:
        """Drain sub-thread pending loads (call from main thread)"""
```

---

## Quick Start

### Launching a Game

```bash
cd py
python main.py [game_data_directory]
```

The default path is `./`. Required files:

- `NSCRIPT.DAT` — Game script (required)
- `GLOVAL.SAV` — Global save (optional)
- `*.SAR` or `*.NSA` — Resource archives (optional)
- Image/audio files (optional)

### Runtime Architecture

```
main.py (main thread)
  └─ NsWindow (pygame window)
         └─ Pygame main loop
              └─ process_render_request()  drains render queue
              └─ pygame event handling (click/keyboard)

  └─ NsThread (sub-thread)
         └─ NScripter.run()
              └─ command dispatch → paint_b() / paint_f()
                   └─ request_render()  enqueues draw commands
```

Render requests (pygame surface operations) are queued from the sub-thread and executed by the main thread to avoid pygame's thread-safety issues.

---

## Save Variables

- `value_num[0..199]` — Local variables (not persisted across saves)
- `value_num[200..4095]` — Global variables (written to GLOVAL.SAV)
- `value_str[0..4095]` — String variables (same partitioning)

---

## Known Limitations

- AVI video playback command `avi` is not implemented
- Some `setwindow` shadow/underline styles are not fully implemented
- Label jump logic in `nscript.DAT` parsing is incomplete
- CD audio track (cdfadeout) features are not implemented

---

*Generated: 2026-05-10*
