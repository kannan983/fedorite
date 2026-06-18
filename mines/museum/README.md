# 🏛️ The Mines Museum

> *Every great mine keeps a museum — the polished specimens, the photographs, the story told for visitors. This is where Fedorite's public face is assembled: blog material, screenshots, brand, and the plan for the website.*

The Museum is **outward-facing**. While the [`minershandbook/`](../minershandbook/) teaches *builders*, the Museum prepares what the *world* sees — blog posts, the visual identity, screenshots, and how to stand up the project site.

---

## 🗺️ What's in the Museum

```
museum/
├── README.md                  ← you are here
├── fedorite-the-mineral.md    ← the real mineralogy + our origin lore (blog-ready)
├── brand-and-palette.md       ← the design system: colors (from the real mineral), logo, fonts
├── how-to-build-the-site.md   ← how to stand up the project website + blog
├── blog/                      ← blog post drafts (Markdown)
│   └── 000-why-i-named-it-fedorite.md
└── screenshots/               ← image vault for posts, the site, and the gallery
    └── README.md
```

---

## 🧠 Mental model: the museum vs the mine

> **🔗 Analogy:** The **mine** (handbook) is the working tunnels — dusty, technical, for the crew. The **museum** is the lobby with lit display cases — curated, beautiful, for visitors and press. Same minerals, different audience. Keep builder-detail in the handbook; keep *story and shine* here.

---

## How we use it (the workflow)

1. **Capture as we go.** Every milestone (a boot, a successful `dnf install`, a themed desktop) → drop a screenshot in `screenshots/` and a few notes. Fresh memories make the best posts.
2. **Draft posts in `blog/`.** Number them; keep the mining voice + a mental model + an analogy (same cadence as the handbook).
3. **Reuse the handbook.** Many blog posts are just a handbook expedition retold for a general audience — the hard work is already done.
4. **Build the site** from [`how-to-build-the-site.md`](how-to-build-the-site.md) when ready to publish.

---

## Blog post ideas (the backlog)
- **"Why I named my OS after a rare mineral"** — origin lore (draft started in `blog/`).
- **"I built a Linux distro and it cracked seven times"** — the ISO expedition (handbook ch. 03).
- **"COPR sounds like copper, so I built a forge"** — the packaging story (handbook ch. 04).
- **"Green ore vs red ore: the real cost of a security distro"** — the honest feasibility (ch. 02).
- **"The Architect and the Builder"** — how the project is made (the Ledger).
- **"230 space groups and one operating system"** — the Fedorov / symmetry nerd-out.

---

## Rules for the Museum
1. **Show, don't just tell** — screenshots and visuals first.
2. **Story over spec** — the blog is the *human* version; link to the handbook for depth.
3. **Brand-consistent** — use the palette and voice from [`brand-and-palette.md`](brand-and-palette.md).
4. **Honest** — even marketing stays no-bias. Real screenshots, real status, real story.

*The Museum fills up as the mine deepens. Add a specimen every time we strike something worth showing.*
