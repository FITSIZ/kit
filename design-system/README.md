# FITSIZ Design System 2027

Единая система оформления FITSIZ для приложения FITSIZ.APP, сайтов, CRM и внутренних систем, дашбордов, коммерческих предложений и каталогов. Версия **2027.1.0**, принята 27.11.2026.

**[Открыть галерею онлайн](https://fitsiz.github.io/kit/design-system/gallery/)** · [исходник галереи](gallery/index.html) · [Описание для ИИ-агентов](AGENT.md) · [Токены](tokens/tokens.json) · [Классы](css/fitsiz.css) · [Шрифты](fonts/README.md) · [Логотипы](../brand/logos/README.md)

Зелёный — цвет защиты, ультрафиолет — то, от чего защищаем. Интерфейс графитовый и спокойный, цвет точечно и в градиентах, тонкие линии, Inter обычного регистра, живое стекло на плавающих элементах, медленные переливы только в точках внимания.

## Что внутри

| Путь | Что это | Для кого |
| --- | --- | --- |
| [AGENT.md](AGENT.md) | Полное описание словами: цвета и пропорции, градиенты, стекло, движение, шрифты, форма, компоненты, применение по продуктам, правильно и неправильно, чек-лист приёмки экрана | ИИ-агенты, дизайнеры, разработчики |
| [tokens/tokens.json](tokens/tokens.json) | Все значения в формате W3C Design Tokens (DTCG) | Источник для сборки |
| [tokens/tokens.css](tokens/tokens.css) | CSS-переменные `--fz-*`: тёмная тема по умолчанию, светлая, плотный режим | Веб |
| [tokens/tokens.ts](tokens/tokens.ts) | Те же токены для React Native и Expo | Приложение |
| [css/fitsiz.css](css/fitsiz.css) | Готовые классы: `.btn`, `.inp`, `.sw`, `.tag`, `.glass`, `.aurora`, `.shimmer`, `.ring` и другие | Веб |
| [fonts/](fonts/README.md) | Russo One, Inter, JetBrains Mono в woff2 и ttf, лицензии SIL OFL 1.1 | Все |
| [gallery/index.html](gallery/index.html) | Живая витрина системы на файлах репозитория | Все |
| [reference/](reference/README.md) | Референсные экраны: приложение, CRM, дашборд, КП и каталог, с PNG | Дизайнеры, разработчики |
| [v1/](v1/) | Предыдущая версия (история, не применять в новых работах) | — |

## Подключение в вебе

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/fonts/fonts.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/tokens/tokens.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/FITSIZ/kit@main/design-system/css/fitsiz.css">

<button class="btn btn-green">Подобрать маску</button>
<span class="tag ok">В наличии</span>
```

Тема: без атрибута — по системной настройке, тёмная по умолчанию; принудительно — `data-theme="dark"` или `"light"` на `<html>`. Без стекла — класс `solid` на `<html>`. Остановить переливы — класс `still`.

Для постоянной версии замените `@main` на тег выпуска, когда он появится.

## Подключение в React Native и Expo

1. Скопируйте `tokens/tokens.ts` и `ttf` из `fonts/` в приложение, подключите шрифты через `useFonts` ([инструкция](fonts/README.md)).
2. Цвета и размеры: `theme("dark").bg`, `tokens.radius.lg`, `tokens.motion.duration.base`.
3. Стекло — `BlurView` из `expo-blur`, градиенты — `LinearGradient` из `expo-linear-gradient` со стопами из `tokens.gradient.*.stops`.

## Как обновлять

Значения меняются только в `tokens/tokens.json`, затем:

```bash
python3 tools/build_tokens.py
python3 tools/build_tokens.py --check
```

Изменение цвета бренда, логотипа или шрифтов требует решения владельца бренда.
