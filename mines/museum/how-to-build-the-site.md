# 🌐 How to Build the Fedorite Site

> *The museum needs a building. This is the plan for the public website + blog — what to use, how it's laid out, and how it reuses everything we've already written.*

This is intentionally pragmatic: a static site (fast, free to host, secure — fitting for a security project) that pulls directly from our Markdown.

---

## 🧠 Mental model: the site is a polished window into the mine

You've already written the content (handbook, museum, lore). The website is just a **display case** around it. Don't write everything twice — **render the Markdown you already have.**

> **🔗 Analogy:** You mined and cut the gems already. The site is the glass case and the lighting, not new gems.

---

## Recommended stack (static, security-friendly)
| Need | Pick | Why |
|---|---|---|
| Site generator | **Astro** (or Hugo / Eleventy) | Fast, Markdown-native, great for docs+blog; Astro has first-class MD/MDX |
| Hosting | **GitHub Pages / Cloudflare Pages / Netlify** | Free, static, HTTPS, no server to attack |
| Docs | render `mines/minershandbook/` directly | the handbook *is* the docs |
| Blog | render `mines/museum/blog/` | drafts become posts |
| Styling | the palette in [`brand-and-palette.md`](brand-and-palette.md) | drop in the CSS variables |

> **Why static?** No database, no server-side code = almost nothing to hack. The right look for a security distro's home.

---

## Suggested site map
```
/                 ← hero: "Fedorite — find the hidden structure" + download button + the gem
/download         ← the ISO + verification (sha256, GPG), mirror links
/docs             ← the Miner's Handbook (rendered from minershandbook/)
/tools            ← the tool catalog (generated from the meta-packages)
/blog             ← posts from museum/blog/
/the-mineral      ← the lore page (from museum/fedorite-the-mineral.md) — great for SEO + charm
/contribute       ← rendered CONTRIBUTING.md
/about            ← the Architect/Builder story (from the Ledger)
```

---

## The homepage (above the fold)
- **Background:** `shaft #14161C` (dark mine).
- **Hero gem:** the faceted rose mark (see brand doc).
- **Headline:** *Fedorite* + tagline *"Find the hidden structure."*
- **Two buttons:** `Download the ISO` (rose) · `dnf copr enable kannan-08/fedorite-tools` (copy-to-clipboard).
- **One-liner:** "A Fedora-based security OS. Daily driver by day, hunting rig by night."

---

## Build steps (when ready — tomorrow is for the OS, this is later)
```bash
# example with Astro
npm create astro@latest fedorite-site
# 1. add the palette CSS variables from brand-and-palette.md
# 2. point a content collection at ../mines/minershandbook and ../mines/museum/blog
# 3. build the /the-mineral page from fedorite-the-mineral.md
# 4. deploy to Cloudflare/GitHub Pages
```

---

## SEO & charm hooks (cheap wins)
- The **`/the-mineral`** page (real mineralogy) is genuinely interesting → earns links + ranks for "fedorite."
- Use the tagline + the **230 space groups** angle in meta descriptions — memorable.
- Each handbook expedition = one long-form post = steady content.

---

## Launch checklist (for later)
- [ ] ISO hosted with **sha256 + GPG signature** + verify instructions
- [ ] `dnf copr enable` command front-and-center
- [ ] Docs (handbook) rendered and navigable
- [ ] Blog with the origin post live
- [ ] Contribute page + link to the repo
- [ ] Dark theme + palette applied
- [ ] Social card using the gem mark

*This doc is the blueprint; we build the actual site after the OS is stable. Tomorrow = the OS.*
