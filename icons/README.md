# Nagi Matsuri

81 иконка на сетке 24 × 24. В меню распускается сакура, в лупе прячется след лапки, в разделе достижений сидит дарума. Иконка шрифта повторяет хирагану あ. Для контраста на тёмном и светлом фоне детали вырезаны из силуэтов.

[Отдельные SVG](matsuri/) · [Спрайт](matsuri.svg) · [Обзор в PNG](../previews/Matsuri.png) · [Скачать HTML для сравнения Matsuri и Shio](https://github.com/aschekreuz/nagi-assets/raw/refs/heads/main/previews/Nagi-Assets.html)

![Иконки Matsuri](matsuri-preview.svg)

В обоих наборах совпадают имена файлов и идентификаторы символов. Для переключения замените `shio` на `matsuri` в путях примеров ниже.

# Nagi Shio

81 иконка для навигации, профиля, списков, сообщений и редактора Nagi. Солнце повторяется в воротах тории, на закладке и флажке. В комментариях и жесте перелистывания появляется волна.

![81 иконка Shio с именами файлов](preview.svg)

## Использование

В [shio](shio/) лежат отдельные SVG с сеткой 24 × 24 и основной линией 1,85. Цвет встроенного SVG задаётся свойством `color`. Идентификаторы в [спрайте](shio.svg) совпадают с именами файлов без расширения.

```html
<button aria-label="Поиск">
  <svg width="20" height="20" aria-hidden="true">
    <use href="./shio.svg#search"></use>
  </svg>
</button>
```

Подключайте спрайт с того же домена, что и страницу. Для иконок в CSS можно использовать альфа-маску.

```css
.nagi-book {
  width: 20px;
  height: 20px;
  background: currentColor;
  mask: url("./shio/book.svg") center / contain no-repeat;
}
```
