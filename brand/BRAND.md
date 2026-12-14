# Yama Brand Identity (Horned Gate v0.1)

**Yama** uses an architectural Devil-Gate mark built from three pure vector primitives: two horned obsidian bastions framing a vertical negative-space `Y` threshold and a floating deep-ruby verdict diamond.

Full interactive guidelines (13 pages), DTCG/CSS/Tailwind design tokens, and font source reports live in [yama-guidelines.pdf](../brand-identity/yama/kit/A/yama-guidelines.pdf), [tokens/](../brand-identity/yama/kit/A/tokens/), and [fonts.md](../brand-identity/yama/kit/A/fonts.md).

## Color Palette

| Role | Light Mode / Print | Dark Mode (`#0F0D11`) |
| --- | --- | --- |
| Primary Ink | `#141115` (Obsidian Carbon) | `#F4F2F5` (Chalk Stone) |
| Verdict Accent | `#B8143F` (Devil Ruby) | `#F25F73` (Bright Ruby) |
| Body Text Ink | `#1C1B1E` (Charcoal Text) | `#F4F2F5` (Chalk Stone) |
| Surface / Ground | `#F6F5F7` (Neutral Chalk) | `#0F0D11` (Abyss Slate) |

## Files

- `brand/svg/yama-symbol-color.svg` and `brand/svg/yama-symbol-dark.svg`: Square symbol marks (`256x256` viewBox, pure vector paths).
- `brand/svg/yama-symbol-black.svg` and `brand/svg/yama-symbol-white.svg`: Single-color monochrome and reversed symbols (`256x256`).
- `brand/svg/yama-icon-square.svg`: Rounded obsidian app-icon tile (`256x256`, `rx="56"`).
- `brand/svg/yama-lockup-light.svg` and `brand/svg/yama-lockup-dark.svg`: Horizontal lockups (`1024x407` nominal size, `~2.513:1` viewBox) pairing the symbol with outlined `Schibsted Grotesk 800` (`OFL-1.1`) `YAMA` wordmark vectors (zero system font dependencies).
- `brand/png/`: Transparent PNG exports (`512x512` `yama-symbol-{color,dark,black,white}.png`, `yama-icon-square.png`, `yama-app-icon-512.png`; `1200x480` `yama-lockup-{light,dark}.png`; `yama-favicon-{16,32,48}.png`) plus multi-size `brand/png/favicon.ico`.

## Typography

- **Display & UI Face:** `Schibsted Grotesk` (`OFL-1.1`, variable `wght`, `tnum` tabular figures, English and Indonesian Latin coverage). UI display tokens in `tokens/fonts.css` start at weight `700` with `0/1000 em` tracking; the horizontal SVG lockup wordmark uses weight `800` uppercase with `+45/1000 em` tracking.

## Usage Rules

- **Clear space:** Maintain at least `1x` the wordmark cap height around all four sides of horizontal lockups (`0.5x` symbol height for standalone marks).
- **Minimum size:** `16 px` for standalone symbols (`brand/png/yama-favicon-16.png` verified); `110 px` wide (`24 px` height) for horizontal lockups.
- **Misuse prohibitions:** Do not stretch, rotate, add drop shadows/glows, recolor outside approved tokens, **bridge the central `Y` threshold gap**, or **omit the ruby brow diamond**.
- **Accessibility note (`WCAG G183`):** Underline inline text links on both light `#F6F5F7` (`#B8143F` on `#1C1B1E`, `2.62:1`) and dark `#0F0D11` (`#F25F73` on `#F4F2F5`, `2.83:1`) backgrounds so link accents stay cleanly distinguishable from body text.
