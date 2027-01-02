# SVG icons

Each set includes individual icons and one sprite. Symbol IDs match the filenames without the extension.

| Set | Files | Sprite | Contact sheet |
| --- | --- | --- | --- |
| Kiriko | [SVGs](kiriko/) | [kiriko.svg](kiriko.svg) | [Preview](kiriko-preview.svg) |
| Shio | [SVGs](shio/) | [shio.svg](shio.svg) | [Preview](preview.svg) |
| Matsuri | [SVGs](matsuri/) | [matsuri.svg](matsuri.svg) | [Preview](matsuri-preview.svg) |
| Yomi | [SVGs](yomi/) | [yomi.svg](yomi.svg) | [Preview](yomi-preview.svg) |

## Use a sprite

Host the sprite on the same origin as the page. The icon inherits the button color.

```html
<button aria-label="Search">
  <svg width="20" height="20" aria-hidden="true">
    <use href="./kiriko.svg#search"></use>
  </svg>
</button>
```

## Use an individual icon

```css
.book {
  display: inline-block;
  width: 20px;
  height: 20px;
  background: currentColor;
  mask: url("./kiriko/book.svg") center / contain no-repeat;
}
```

![Kiriko icon sheet](kiriko-preview.svg)
