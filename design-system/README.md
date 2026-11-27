# FITSIZ Design System

Общая дизайн-система для публичных сайтов, внутренних интерфейсов и приложений FITSIZ.

**Статус.** Действующая версия — **v1**: токены, стили и три компонента. **Версия 2.0 — черновик на согласовании**: токены, описание для ИИ-агентов и шрифты уже здесь, компоненты 2.0 в работе. До выпуска 2.0 v1 сохраняется без изменений.

## 2.0 — черновик

| Файл | Что внутри |
| --- | --- |
| [AGENT.md](AGENT.md) | Полное описание для ИИ-агентов и разработчиков: роли цветов, радиусы, глубина, стекло, типографика, компоненты, запреты, примеры, открытые вопросы |
| [tokens/tokens.json](tokens/tokens.json) | Токены в формате W3C Design Tokens (DTCG): `$value`, `$type`, `$description` |
| [tokens/tokens.css](tokens/tokens.css) | CSS-переменные `--fz-*`, тёмная и светлая темы, плотный режим |
| [tokens/tokens.ts](tokens/tokens.ts) | Те же токены для React Native и TypeScript |
| [fonts/](fonts/README.md) | Russo One, Inter, JetBrains Mono в woff2 и ttf, лицензии SIL OFL 1.1, подключение для веба и Expo |

`tokens.css` и `tokens.ts` собираются из `tokens.json`: `python3 tools/build_tokens.py`. Тема переключается атрибутом `data-theme="dark"` или `"light"` на `<html>`; без атрибута действует системная настройка.

## Состав v1

| Файл | Что внутри |
| --- | --- |
| [v1/colors_and_type.css](v1/colors_and_type.css) | CSS-переменные цвета, отступов, радиусов, типографики и базовые классы |
| [v1/tokens.json](v1/tokens.json) | Те же значения токенов в JSON |
| [v1/components/Button](v1/components/Button/Button.jsx) | Кнопка: `primary`, `lime`, `ghost`, `dark`; размеры `sm`, `md`, `lg` |
| [v1/components/Badge](v1/components/Badge/Badge.jsx) | Метка: `green`, `lime`, `outline`, `ghost` |
| [v1/components/Card](v1/components/Card/Card.jsx) | Карточка: `surface`, `accent`, `lime`, `outline`; параметр `large` |
| [v1/fonts](v1/fonts/) | Russo One и лицензия SIL OFL 1.1 |
| [reference/baseline.json](reference/baseline.json) | Четыре цвета бренда и роли шрифтов из брендбука |

## Подключение v1

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Fitsiz/kit@main/design-system/v1/colors_and_type.css">
<button class="btn btn-primary">Подобрать маску</button>
```

Компоненты написаны для React (`React.createElement`, без сборки). Для постоянной версии используйте тег выпуска вместо `main`, когда он появится.

Основные правила v1: четыре цвета бренда, без градиентов и теней, заголовки Russo One в верхнем регистре, текст Inter, радиус кнопок 16 px, карточек 20–24 px.
