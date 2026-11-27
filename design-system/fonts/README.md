# Шрифты FITSIZ Design System 2027

| Шрифт | Роль | Начертания | Версия | Источник | Лицензия |
| --- | --- | --- | --- | --- | --- |
| Russo One | Голос бренда: логотип, обложки, упаковка, заголовки КП. Только верхний регистр, не для интерфейса | 400 | 1.001 | [google/fonts, ofl/russoone](https://github.com/google/fonts/tree/main/ofl/russoone) | [SIL OFL 1.1](russo-one/OFL.txt), зарезервированное имя «Russo» |
| Inter | Интерфейс и текст. 300 — крупные цифры | 300, 400, 500, 600, 700 | 4.1 | [rsms/inter, выпуск v4.1](https://github.com/rsms/inter/releases/tag/v4.1) | [SIL OFL 1.1](inter/OFL.txt) |
| JetBrains Mono | Артикулы, штрихкоды, технические поля | 400, 500 | 2.304 | [JetBrains/JetBrainsMono, выпуск v2.304](https://github.com/JetBrains/JetBrainsMono/releases/tag/v2.304) | [SIL OFL 1.1](jetbrains-mono/OFL.txt) |

Каждое начертание лежит в двух форматах: `woff2` для веба и `ttf` для приложений, документов и печати. Файлы Inter и JetBrains Mono взяты из официальных выпусков без изменений. `RussoOne-Regular.woff2` получен из официального `ttf` упаковкой в WOFF2 без подмножеств и правок глифов.

Лицензия SIL OFL 1.1 разрешает использовать, встраивать и распространять шрифты, в том числе в коммерческих продуктах. Продавать сами файлы шрифтов отдельно нельзя. Изменённую версию Russo One нельзя называть «Russo». Текст лицензии должен сопровождать файлы.

## Веб

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Fitsiz/kit@main/design-system/fonts/fonts.css">
```

Или скопируйте папку `fonts/` в проект и подключите [fonts.css](fonts.css). Пример одного начертания:

```css
@font-face {
  font-family: "Inter";
  src: url("inter/Inter-Regular.woff2") format("woff2"), url("inter/Inter-Regular.ttf") format("truetype");
  font-weight: 400;
  font-display: swap;
}
```

## React Native и Expo

Скопируйте `ttf` в `assets/fonts/` приложения:

```tsx
import { useFonts } from "expo-font";

export function useFitsizFonts() {
  const [loaded] = useFonts({
    "RussoOne-Regular": require("./assets/fonts/RussoOne-Regular.ttf"),
    "Inter-Light": require("./assets/fonts/Inter-Light.ttf"),
    "Inter-Regular": require("./assets/fonts/Inter-Regular.ttf"),
    "Inter-Medium": require("./assets/fonts/Inter-Medium.ttf"),
    "Inter-SemiBold": require("./assets/fonts/Inter-SemiBold.ttf"),
    "Inter-Bold": require("./assets/fonts/Inter-Bold.ttf"),
    "JetBrainsMono-Regular": require("./assets/fonts/JetBrainsMono-Regular.ttf"),
    "JetBrainsMono-Medium": require("./assets/fonts/JetBrainsMono-Medium.ttf"),
  });
  return loaded;
}
```

В React Native начертание задаётся именем семейства: `fontFamily: "Inter-Bold"`, а не `fontWeight`. Имена совпадают с `fontFamilyNative` в [tokens.ts](../tokens/tokens.ts).
