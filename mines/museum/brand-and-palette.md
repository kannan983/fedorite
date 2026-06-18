# 🎨 Fedorite Brand & Palette

> *The colors are not a mood board — they are the mineral. Rose, pearl, and colorless are fedorite's real diaphaneity (see [`fedorite-the-mineral.md`](fedorite-the-mineral.md)). We mine the palette from the earth and set it down here, on day one, so the whole OS, site, and tools stay coherent forever.*

---

## 🧠 Mental model: dig down into the rock

A security OS lives in the dark (the terminal, the shaft) and is lit by the gem's glow. So the palette is a **dark mineral base** (the rock you've dug into) with **fedorite-rose accents** (the precious seam) and **pearl-white text** (the polished face). Light = the valuable thing; dark = where you found it.

> **🔗 Analogy:** A miner's headlamp on rose-pink ore against black rock. That single image *is* the theme.

---

## The core palette

### Base — "the rock you dug into" (dark)
| Token | Hex | Use |
|---|---|---|
| `shaft` (background) | `#14161C` | App/desktop background — the deep shaft |
| `ore` (surface) | `#1F232D` | Panels, cards, terminal background |
| `vein` (border/muted) | `#2C3340` | Borders, dividers, muted UI |
| `dust` (muted text) | `#8A93A6` | Secondary text, comments |

### Gem — "the precious seam" (accents, from the real colors)
| Token | Hex | From the mineral | Use |
|---|---|---|---|
| `fedorite-rose` ★ | `#E06B8B` | **Light red** | Primary accent — buttons, prompt, highlights, logo |
| `rose-glow` | `#F08AA6` | rose, lit | Hover/active, focus rings |
| `pearl` | `#F1EBE9` | **Pearl white** | Primary text, headings |
| `crystal` | `#9FC7DA` | **Colorless / transparent** (cool glint) | Links, info, selection |
| `vitreous-gold` | `#E6C079` | **vitreous luster** glint | Sparingly: warnings, special highlights |

### Functional (kept mineral-coherent)
| Token | Hex | Use |
|---|---|---|
| `danger` | `#E0556E` | Errors, destructive actions (a deeper rose-red) |
| `success` | `#6FB58C` | Success (an "associated mineral" green) |
| `warning` | `#E6C079` | Warnings (the vitreous gold) |
| `info` | `#9FC7DA` | Info (crystal) |

```
  shaft #14161C   ore #1F232D   vein #2C3340
  ─────────────────────────────────────────
  ROSE #E06B8B  ●   glow #F08AA6  ●   pearl #F1EBE9  ○
  crystal #9FC7DA ◐   gold #E6C079 ◔
```

> **Contrast note:** `pearl` on `shaft`/`ore` is high-contrast and readable; `fedorite-rose` on `shaft` passes for large text/UI accents. Always check WCAG AA for body text (use `pearl`, not `rose`, for paragraphs).

---

## Typography (suggested)
- **Display / headings:** a geometric or crystalline sans — e.g. *Space Grotesk*, *Sora*, or *Lexend*. (Crisp, faceted feel.)
- **Body / UI:** *Inter* or *IBM Plex Sans* — neutral, legible.
- **Mono / terminal:** *JetBrains Mono*, *Fira Code*, or *IBM Plex Mono*. Set terminal accent = `fedorite-rose` prompt on `ore` background.

---

## Logo & motif ideas (witty/nerdy)
- **Primary mark:** a faceted gem/crystal in `fedorite-rose`, drawn as overlapping `{001}` *layers* (nodding to the sheet-silicate cleavage and our 3-layer model).
- **Symmetry wink:** build the mark on a hexagonal/triclinic grid; optionally hide the number **230** (Fedorov's space groups) in the geometry.
- **Wordmark:** "Fedorite" in the display face, the dot of the gem replacing a letter accent.
- **Tagline options:** *"Find the hidden structure."* · *"230 space groups. One OS."* · *"Dig deeper."*

---

## Where the palette gets applied (the plan)
| Surface | What to theme | Notes |
|---|---|---|
| **KDE Plasma** | a custom **Global Theme** (color scheme + Plasma style) | colors above → a `.colors` scheme; ship as a package later |
| **SDDM login** | login theme | dark shaft bg, rose accent, pearl text |
| **Boot splash (Plymouth)** | the gem mark + subtitle *"230 space groups…"* | first impression |
| **Konsole** | color scheme + rose prompt | `ore` bg, `pearl` fg, `rose` cursor/prompt |
| **Wallpaper** | rose ore on black rock / faceted crystal | a few variants |
| **Website / blog** | same tokens as CSS variables | see [`how-to-build-the-site.md`](how-to-build-the-site.md) |
| **Tool menus** | category icons in a mineral motif | maps to the tool-belts |

### Drop-in CSS variables (for the site)
```css
:root{
  --shaft:#14161C; --ore:#1F232D; --vein:#2C3340; --dust:#8A93A6;
  --fedorite-rose:#E06B8B; --rose-glow:#F08AA6;
  --pearl:#F1EBE9; --crystal:#9FC7DA; --vitreous-gold:#E6C079;
  --danger:#E0556E; --success:#6FB58C; --warning:#E6C079; --info:#9FC7DA;
}
```

---

## Brand rules (keep from the start)
1. **Rose is the hero accent; pearl is the voice (text); shaft/ore are the stage.** Don't flood with rose — it's the precious seam, used sparingly.
2. **Colors trace to the mineral.** If you add a color, justify it from fedorite's real properties or associated minerals.
3. **Dark-first.** Fedorite is a dark theme by default (it's a mine). A light variant can come later but is not the identity.
4. **The gem = the layers.** Logo and motifs echo sheet/`{001}` layering and symmetry.

*Everything here is provisional design intent until we theme the real ISO — but the palette and rules are locked now, exactly as the Architect asked.*
