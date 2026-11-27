# FITSIZ Design System

Общая дизайн-система для публичных сайтов, внутренних интерфейсов и приложений FITSIZ.

**Статус.** Здесь опубликована **v1** — текущие токены, стили и три компонента. **Версия 2.0 в работе**: новые токены, состояния компонентов, вариант для навигации и мобильных приложений. До выпуска 2.0 v1 сохраняется без изменений.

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
