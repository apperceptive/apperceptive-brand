# Apperceptive brand

The colors, fonts and monogram shared by every Apperceptive site, written once.

| File | What |
|---|---|
| `tokens.css` | Light and dark colors as CSS variables, and the font stacks `--font-sans` and `--font-sans-jp` |
| `fonts.css` | The `@font-face` rules for Figtree, one variable font for weights 300 to 900 |
| `fonts/` | Figtree as WOFF2, Latin and Latin Extended, from the `@fontsource-variable/figtree` 6.0.0 package |
| `apperceptive-monogram.svg` | The "ap" monogram, designed in 2020 for the Apperceptive Systems project, recolored in 2026 |

## Using it in a site

Put `tokens.css`, `fonts.css` and `fonts/` in the site's static folder (keeping `fonts/` beside `fonts.css`), and link them before the site's own stylesheet. The repository is public, so a build can also fetch them straight from GitHub.

```html
<link rel="stylesheet" href="/brand/fonts.css">
<link rel="stylesheet" href="/brand/tokens.css">
```

A site's own CSS then uses `font-family: var(--font-sans)` and the color variables, and adds only what is particular to it. When a value changes here, copy the files again and open a pull request in each site.

A site with a Content-Security-Policy needs `font-src 'self'` for the fonts, and `style-src 'self'`.

### Pages that show Japanese

Figtree has no kana or kanji. On those pages use `font-family: var(--font-sans-jp)` and load Noto Sans JP from Google Fonts, which sends only the slices of the font a page uses:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap" rel="stylesheet">
```

A site with a Content-Security-Policy must then allow `style-src https://fonts.googleapis.com` and `font-src https://fonts.gstatic.com` on those pages only.

## Licenses

Figtree is copyright 2022 The Figtree Project Authors (<https://github.com/erikdkennedy/figtree>) and is licensed under the SIL Open Font License 1.1 (<https://openfontlicense.org>). Noto Sans JP is loaded from Google Fonts under the same license. The monogram, the names Apperceptive, Appercepticon, Apperceptorium and Apperceptoricon, and the color pairing are Apperceptive's: all rights reserved, and nothing in this repository licenses their use.
