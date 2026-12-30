# Nagi Type

Шесть вариативных гарнитур Nagi с кириллицей и латиницей. Ось насыщенности `wght` охватывает диапазон 350–800. У всех цифр внутри гарнитуры одинаковая ширина. Для строчной «а» и латинской «a» есть второй рисунок в наборе `ss01`.

[Скачать HTML для сравнения всех шести шрифтов на своём тексте](https://github.com/aschekreuz/nagi-assets/raw/refs/heads/main/previews/Nagi-Assets.html) · [Образец Mochi и Raijin в PNG](../previews/Mochi-Raijin.png)

![Mochi и Raijin](festival.svg)

![Сравнение четырёх гарнитур Nagi](preview.svg)

| Гарнитура | Рисунок | Установка | Для сайта |
| --- | --- | --- | --- |
| Mochi | Мягкие окончания штрихов, сердечки вместо точек и рукописная «т» | [TTF](ttf/Nagi-Mochi.ttf) | [WOFF2](woff2/nagi-mochi.woff2) |
| Raijin | Наклонный заголовочный шрифт с цельными угловатыми контурами и восклицательным знаком в форме молнии | [TTF](ttf/Nagi-Raijin.ttf) | [WOFF2](woff2/nagi-raijin.woff2) |
| Sora | Округлые формы, открытые просветы и слегка наклонная перекладина «е» | [TTF](ttf/Nagi-Sora.ttf) | [WOFF2](woff2/nagi-sora.woff2) |
| Kaku | Мягкие прямоугольники, срезы штрихов, одноэтажная «а» и перечёркнутый ноль | [TTF](ttf/Nagi-Kaku.ttf) | [WOFF2](woff2/nagi-kaku.woff2) |
| Nami | Мягкий гротеск с волнообразной перекладиной «А» | [TTF](ttf/Nagi-Nami.ttf) | [WOFF2](woff2/nagi-nami.woff2) |
| Tsuki | Контрастная антиква с изогнутыми перекладинами и ромбовидными точками | [TTF](ttf/Nagi-Tsuki.ttf) | [WOFF2](woff2/nagi-tsuki.woff2) |

В Mochi и Raijin по 258 знаков. В Sora и Kaku по 256 знаков, в Nami и Tsuki по 254. Поддерживаются все буквы русского алфавита. Для японского текста предусмотрите запасной шрифт. В гарнитуры включены отдельные знаки 凪, 月, 波 и дополнительно 空, 角 в Sora и Kaku. В Mochi и Raijin добавлены 雷 и 串.

## Подключение

Сохраните [nagi.css](nagi.css) вместе с каталогом `woff2` и подключите таблицу стилей.

```css
body { font: 450 16px/1.5 "Nagi Sora", system-ui, sans-serif; }
h1, h2 { font: 610 32px/1.2 "Nagi Kaku", system-ui, sans-serif; }
.alternate { font-feature-settings: "ss01" 1; }
```

## Исходники

Контуры, метрики, кернинг и сборка вариативных начертаний находятся в [typefaces.py](source/typefaces.py). Штрихи Mochi и диакритика обеих гарнитур описаны в [festival.py](source/festival.py). Для Raijin 1.100 используются [цельные контуры](source/raijin.py). Скрипт не читает установленные шрифты. Для повторной сборки запустите команды из каталога `fonts` в Python 3.12.

```sh
python3 -m pip install 'fonttools[woff]==4.61.1'
python3 source/typefaces.py ttf woff2
```
