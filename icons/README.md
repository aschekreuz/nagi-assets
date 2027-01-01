# Иконки Nagi

В каждом наборе 90 знаков на сетке 24 × 24. Имена SVG и идентификаторы символов в спрайтах совпадают. Для смены набора достаточно поменять путь, сохранив имя значка.

| Набор | Отдельные SVG | Спрайт | Все значки |
| --- | --- | --- | --- |
| Shio | [shio](shio/) | [shio.svg](shio.svg) | [Лист Shio](preview.svg) |
| Kiriko | [kiriko](kiriko/) | [kiriko.svg](kiriko.svg) | [Лист Kiriko](kiriko-preview.svg) |
| Yomi | [yomi](yomi/) | [yomi.svg](yomi.svg) | [Лист Yomi](yomi-preview.svg) |
| Matsuri | [matsuri](matsuri/) | [matsuri.svg](matsuri.svg) | [Лист Matsuri](matsuri-preview.svg) |

В [автономном каталоге](../previews/Nagi-Assets.html) можно менять размер иконок, фон и скачивать отдельные файлы.

## Shio

В сердце и облачке комментария виден гребень волны. В лупе, закладке и щите высечены полумесяцы. Точки на стрелках повторяют форму жемчужины.

![Shio](preview.svg)

## Kiriko

Тонкие линии напоминают гравировку по стеклу. Уведомления обозначает колокольчик фурин, профиль — табличка эма, клуб — цветок сливы. Контуры кимоно и кисти читаются в одном цвете.

![Kiriko](kiriko-preview.svg)

## Yomi

Синоби с высоким шарфом обозначает пользователя, театральная маска они — персонажа. На закладке спрятана бабочка из Umineko, а в значке спойлера — цикада из Higurashi.

![Yomi](yomi-preview.svg)

## Matsuri

В меню распускается сакура, в лупе прячется след лапки. Силуэты напоминают о летнем празднике.

![Matsuri](matsuri-preview.svg)

## Использование

Цвет встроенного SVG задаётся свойством `color`. Сохраните спрайт рядом с HTML и укажите имя символа после решётки.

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
