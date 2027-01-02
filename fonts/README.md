# Nagi typefaces

[Compare the eight families](https://aschekreuz.github.io/nagi/assets.html#fonts) · [Install TTF](ttf/) · [Use WOFF2](woff2/)

| Family | Design |
| --- | --- |
| Sora | Rounded shapes and open counters |
| Nami | A soft sans with a wave across the capital A |
| Kaku | Squared curves and a slashed zero |
| Kairo | Narrow numerals and angled terminals |
| Tsuki | A high-contrast serif with diamond dots |
| Mochi | Handwritten letters with soft endings |
| Fude | Brush lettering with tapered strokes |
| Raijin | Slanted display lettering with a lightning-shaped exclamation mark |

All families share a variable weight axis from 350 to 800 and tabular digits. They support Latin and Russian Cyrillic. Use a fallback font for Japanese text.

## Web use

Keep [nagi.css](nagi.css) beside the `woff2` folder and link the stylesheet from your page.

```css
body { font: 450 16px/1.5 "Nagi Kairo", system-ui, sans-serif; }
h1, h2 { font: 610 32px/1.2 "Nagi Fude", serif; }
.alternate { font-feature-settings: "ss01" 1; }
```

## Build

Run these commands from the fonts directory with Python 3.12.

```sh
python3 -m pip install 'fonttools[woff]==4.61.1'
python3 source/typefaces.py ttf woff2
```
