# emp_firstlight

> **Believed to be the first Empires Mod map generated entirely through AI assistance.**

`emp_firstlight` is a classic [Empires Mod](https://www.empiresmod.com/) map created through a single
conversation between a human prompt author and [Anthropic Claude](https://www.anthropic.com/).
No Hammer Editor was opened. The map source was generated programmatically in Python,
compiled with the Source SDK tools, and iterated based on human feedback — all within one session.

The full session transcript is preserved in [`docs/TRANSCRIPT.md`](docs/TRANSCRIPT.md).

---

## Screenshots

| v1.1 — IMP base | v1.1 — Centre field |
|:---:|:---:|
| ![IMP base](screenshots/v1.1/emp_firstlight-v1.1-1.jpg) | ![Centre field](screenshots/v1.1/emp_firstlight-v1.1-2.jpg) |

| v1.1 — NF base | v1.0 — First compile |
|:---:|:---:|
| ![NF base](screenshots/v1.1/emp_firstlight-v1.1-3.jpg) | ![v1.0](screenshots/v1.0/emp_firstlight-v1.jpg) |

---

## Map overview

| Property | Value |
|---|---|
| **Filename** | `emp_firstlight` |
| **Type** | Classic (commanders, base building, resource control) |
| **Size** | 12,288 × 12,288 units (~229 × 229 metres) |
| **Teams** | Imperials (IMP) vs Northern Faction (NF) |
| **Layout** | Symmetric north/south bases, open centre field |

### Features

- Grass-covered open terrain (`nature/grassfloor002a`)
- Pre-built barracks and starting refineries for both teams
- Commander vehicle spawn points, clear of all other structures
- Two contested resource points in the centre field
- Low concrete cover walls near each base to deter spawn-killing
- Team-specific spawn points (`emp_info_player_imp` / `emp_info_player_nf`)

---

## How to install

1. Install [Empires Mod (free)](https://store.steampowered.com/app/17740/Empires_Mod/) via Steam.
2. Copy `emp_firstlight.bsp` into your Empires maps folder:
   ```
   <Steam>\steamapps\common\Empires\empires\maps\
   ```
3. Launch Empires Mod, open the console and run:
   ```
   map emp_firstlight
   ```

---

## How it was made

The map was not hand-authored in Hammer Editor. Instead:

1. **[`generate_map.py`](generate_map.py)** writes `emp_firstlight.vmf` — a Valve Map Format
   source file — by constructing all brushes and entities programmatically.
2. **[`compile.bat`](compile.bat)** runs the Source SDK compile pipeline:
   | Step | Tool | Purpose |
   |---|---|---|
   | 1 | `vbsp.exe` | Converts VMF → BSP geometry and BSP tree |
   | 2 | `vvis.exe` | Computes inter-leaf visibility (PVS) |
   | 3 | `vrad.exe` | Radiosity lighting (5-bounce, 84 k patches) |

To regenerate from source:

```bash
python generate_map.py
compile.bat
```

Requires: [Empires Mod](https://store.steampowered.com/app/17740/Empires_Mod/) installed via Steam
(provides `bin\vbsp.exe`, `bin\vvis.exe`, `bin\vrad.exe`, and the Empires FGD).

---

## Development history

| Version | Description |
|---|---|
| **v1.0** | First compile: functional, but ground was invisible (TOOLSNODRAW), bases were cramped, no cover |
| **v1.1** | Grass ground texture; entity spacing corrected; concrete cover walls added near each base |

---

## Credits

| Role | Credit |
|---|---|
| **Prompt Author** | [ethzero](https://github.com/ethzero) |
| **AI Assistance** | [Anthropic Claude](https://www.anthropic.com/) — claude-sonnet-4-6 |
| **Engine & Toolchain** | [Valve Software](https://www.valvesoftware.com/) — Source Engine, BSP SDK (vbsp/vvis/vrad), Valve Developer Community documentation |
| **Game** | [Empires Mod Team](https://www.empiresmod.com/) — Empires Mod (free on Steam) |
| **Inspiration** | The countless human Empires map authors whose maps, conventions, and creativity made this project possible and meaningful |

*Assisted-by: Anthropic Claude (claude-sonnet-4-6)*

---

## Repository contents

```
emp_firstlight/
├── generate_map.py          # Map generator — writes emp_firstlight.vmf
├── compile.bat              # Source SDK compile script
├── emp_firstlight.vmf       # Valve Map Format source file
├── emp_firstlight.bsp       # Compiled, playable map (copy to Empires/maps/)
├── docs/
│   └── TRANSCRIPT.md        # Full session transcript
└── screenshots/
    ├── v1.0/                # First compile screenshots
    └── v1.1/                # Post-feedback screenshots
```

---

## Licence

Source code and generated map files in this repository are released under the
[MIT Licence](LICENCE).

Empires Mod, the Source Engine, and all related game assets remain the property
of their respective owners and are not covered by this licence.
