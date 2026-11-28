# Логотипы FITSIZ

Готовые файлы под типовые задачи, в палитре **FITSIZ Design System 2027**. Знак не перерисован и не перекрашен: файлы собраны из растровых мастеров уменьшением и размещением на фоне.

- [tools/build_brand_assets.py](../../tools/build_brand_assets.py) — логотипы, монограммы, иконки на чёрном и белом (Pillow).
- [tools/render_brand_assets.mjs](../../tools/render_brand_assets.mjs) — обложки, аватары и крупные иконки на авроре и ультрафиолете (браузер, токены 2027).

**Вектор SVG — первый выбор для сайта и печати.** 12 файлов: три знака × четыре варианта. SVG получены обводкой растровых мастеров (potrace) без увеличения; цвета приведены к брендбуку — знак `#121212` (или белый), лепесток `#42BA1A`. Совпадение формы с мастером по площади (IoU) — 0,997–0,999, наибольшее отклонение контура — 1–2 px на 6000 px. Файлы масштабируются без потерь, вес 5–14 КБ. Это обводка растра, а не исходный файл дизайнера: для крупной полиграфии форму стоит сверить с брендбуком. PNG ниже собраны из растровых мастеров и подходят для мест, где SVG не принимается.

## Вектор — SVG

| Знак | Файл | Фон |
| --- | --- | --- |
| Основной знак | [fitsiz-logo-color-on-light.svg](primary/fitsiz-logo-color-on-light.svg) | светлый фон |
| Основной знак | [fitsiz-logo-color-on-dark.svg](primary/fitsiz-logo-color-on-dark.svg) | тёмный фон, аврора |
| Основной знак | [fitsiz-logo-mono-black.svg](primary/fitsiz-logo-mono-black.svg) | одноцветный чёрный |
| Основной знак | [fitsiz-logo-mono-white.svg](primary/fitsiz-logo-mono-white.svg) | одноцветный белый |
| «fitsiz company» | [fitsiz-company-color-on-light.svg](company/fitsiz-company-color-on-light.svg) | светлый фон |
| «fitsiz company» | [fitsiz-company-color-on-dark.svg](company/fitsiz-company-color-on-dark.svg) | тёмный фон, аврора |
| «fitsiz company» | [fitsiz-company-mono-black.svg](company/fitsiz-company-mono-black.svg) | одноцветный чёрный |
| «fitsiz company» | [fitsiz-company-mono-white.svg](company/fitsiz-company-mono-white.svg) | одноцветный белый |
| Монограмма FS | [fs-monogram-color-on-light.svg](monogram/fs-monogram-color-on-light.svg) | светлый фон |
| Монограмма FS | [fs-monogram-color-on-dark.svg](monogram/fs-monogram-color-on-dark.svg) | тёмный фон, аврора |
| Монограмма FS | [fs-monogram-mono-black.svg](monogram/fs-monogram-mono-black.svg) | одноцветный чёрный |
| Монограмма FS | [fs-monogram-mono-white.svg](monogram/fs-monogram-mono-white.svg) | одноцветный белый |

## Правила

- **Охранное поле** вокруг знака — не меньше высоты буквы «f». В `primary/`, `company/` и `monogram/` логотип обрезан по контуру, поле добавляйте при вёрстке.
- **Минимальный размер:** логотип — 80 px по высоте на экране, монограмма — 24 px.
- **Не перекрашивать.** Зелёный лепесток всегда зелёный. Тёмный фон и аврора — `color-on-dark`, светлый — `color-on-light`, одноцветное применение на тёмном — `mono-white`.
- **Не растягивать**, не поворачивать, не добавлять тени, обводки, стекло и эффекты. Логотип всегда плоский.
- **Фон:** чёрный `#121212`, белый, аврора или ультрафиолетовый градиент из токенов. На пёстрый фон или фото — только на сплошной плашке.

## Основной логотип — primary/

PNG с прозрачным фоном, ширина 480 / 960 / 1920 px (@1x / @2x / @4x).

| Задача | Файл | Размер, px | Фон |
| --- | --- | --- | --- |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-color-on-dark@1x.png](primary/fitsiz-logo-color-on-dark@1x.png) | 480×156 | прозрачный, для тёмного фона |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-color-on-dark@2x.png](primary/fitsiz-logo-color-on-dark@2x.png) | 960×311 | прозрачный, для тёмного фона |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-color-on-dark@4x.png](primary/fitsiz-logo-color-on-dark@4x.png) | 1920×623 | прозрачный, для тёмного фона |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-color-on-light@1x.png](primary/fitsiz-logo-color-on-light@1x.png) | 480×156 | прозрачный, для светлого фона |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-color-on-light@2x.png](primary/fitsiz-logo-color-on-light@2x.png) | 960×311 | прозрачный, для светлого фона |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-color-on-light@4x.png](primary/fitsiz-logo-color-on-light@4x.png) | 1920×623 | прозрачный, для светлого фона |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-mono-white@1x.png](primary/fitsiz-logo-mono-white@1x.png) | 480×156 | прозрачный, одноцветный белый |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-mono-white@2x.png](primary/fitsiz-logo-mono-white@2x.png) | 960×311 | прозрачный, одноцветный белый |
| Основной логотип: сайт, документы, презентации | [fitsiz-logo-mono-white@4x.png](primary/fitsiz-logo-mono-white@4x.png) | 1920×622 | прозрачный, одноцветный белый |

## «fitsiz company» — company/

Для официальных и юридических материалов. PNG есть только для светлого фона; для тёмного фона и одноцветные версии — в SVG выше.

| Задача | Файл | Размер, px | Фон |
| --- | --- | --- | --- |
| «fitsiz company»: официальные и юридические материалы | [fitsiz-company-color-on-light@1x.png](company/fitsiz-company-color-on-light@1x.png) | 480×214 | прозрачный, для светлого фона |
| «fitsiz company»: официальные и юридические материалы | [fitsiz-company-color-on-light@2x.png](company/fitsiz-company-color-on-light@2x.png) | 960×428 | прозрачный, для светлого фона |
| «fitsiz company»: официальные и юридические материалы | [fitsiz-company-color-on-light@4x.png](company/fitsiz-company-color-on-light@4x.png) | 1920×856 | прозрачный, для светлого фона |

## Монограмма FS — monogram/

| Задача | Файл | Размер, px | Фон |
| --- | --- | --- | --- |
| Монограмма: компактные места | [fs-monogram-color-on-dark-256.png](monogram/fs-monogram-color-on-dark-256.png) | 256×174 | прозрачный, для тёмного фона |
| Монограмма: компактные места | [fs-monogram-color-on-dark-512.png](monogram/fs-monogram-color-on-dark-512.png) | 512×347 | прозрачный, для тёмного фона |
| Монограмма: компактные места | [fs-monogram-color-on-dark-1024.png](monogram/fs-monogram-color-on-dark-1024.png) | 1024×694 | прозрачный, для тёмного фона |
| Монограмма: компактные места | [fs-monogram-color-on-light-256.png](monogram/fs-monogram-color-on-light-256.png) | 256×174 | прозрачный, для светлого фона |
| Монограмма: компактные места | [fs-monogram-color-on-light-512.png](monogram/fs-monogram-color-on-light-512.png) | 512×347 | прозрачный, для светлого фона |
| Монограмма: компактные места | [fs-monogram-color-on-light-1024.png](monogram/fs-monogram-color-on-light-1024.png) | 1024×694 | прозрачный, для светлого фона |
| Монограмма: компактные места | [fs-monogram-mono-white-256.png](monogram/fs-monogram-mono-white-256.png) | 256×173 | прозрачный, одноцветный белый |
| Монограмма: компактные места | [fs-monogram-mono-white-512.png](monogram/fs-monogram-mono-white-512.png) | 512×347 | прозрачный, одноцветный белый |
| Монограмма: компактные места | [fs-monogram-mono-white-1024.png](monogram/fs-monogram-mono-white-1024.png) | 1024×694 | прозрачный, одноцветный белый |
| Монограмма в квадрате | [fs-monogram-square-dark-512.png](monogram/fs-monogram-square-dark-512.png) | 512×512 | #121212 |
| Монограмма в квадрате | [fs-monogram-square-light-512.png](monogram/fs-monogram-square-light-512.png) | 512×512 | #FFFFFF |
| Монограмма в квадрате | [fs-monogram-square-dark-1024.png](monogram/fs-monogram-square-dark-1024.png) | 1024×1024 | #121212 |
| Монограмма в квадрате | [fs-monogram-square-light-1024.png](monogram/fs-monogram-square-light-1024.png) | 1024×1024 | #FFFFFF |

## Иконка сайта и приложения — favicon/

Мелкие размеры 16–48 px — на чистом чёрном: аврора в них превращается в пятно. Крупные иконки 180–512 px — на авроре (основные); версии на чёрном сохранены.

| Задача | Файл | Размер, px | Фон |
| --- | --- | --- | --- |
| Иконка вкладки браузера | [favicon-16.png](favicon/favicon-16.png) | 16×16 | #121212 |
| Иконка вкладки браузера | [favicon-32.png](favicon/favicon-32.png) | 32×32 | #121212 |
| Иконка вкладки браузера | [favicon-48.png](favicon/favicon-48.png) | 48×48 | #121212 |
| Иконка вкладки браузера | [favicon.ico](favicon/favicon.ico) | 16, 32, 48 | #121212 |
| Иконка на экране iPhone и iPad | [apple-touch-icon.png](favicon/apple-touch-icon.png) | 180×180 | #121212 |
| Иконка Android и PWA | [android-chrome-192.png](favicon/android-chrome-192.png) | 192×192 | #121212 |
| Иконка Android и PWA | [android-chrome-512.png](favicon/android-chrome-512.png) | 512×512 | #121212 |
| Адаптивная иконка Android (maskable) | [maskable-512.png](favicon/maskable-512.png) | 512×512 | #121212 |
| Иконка на экране iPhone и iPad, основная | [apple-touch-icon-aurora.png](favicon/apple-touch-icon-aurora.png) | 180×180 | аврора |
| Иконка Android и PWA, основная | [android-chrome-192-aurora.png](favicon/android-chrome-192-aurora.png) | 192×192 | аврора |
| Иконка Android и PWA, основная | [android-chrome-512-aurora.png](favicon/android-chrome-512-aurora.png) | 512×512 | аврора |
| Адаптивная иконка Android (maskable), основная | [maskable-512-aurora.png](favicon/maskable-512-aurora.png) | 512×512 | аврора |

Подключение: скопируйте файлы папки в корень сайта и добавьте в `<head>`:

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" href="/apple-touch-icon-aurora.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#121212">
```

[site.webmanifest](favicon/site.webmanifest) ссылается на иконки на авроре. В `maskable-512*.png` знак целиком лежит внутри безопасной зоны — круга диаметром 80 % стороны.

## Аватары соцсетей — social/

Квадратные файлы. Площадки обрезают аватар в круг; знак лежит внутри круга с полем не меньше 15 % стороны. Основной аватар — на авроре, ультрафиолетовый — для акций, чёрный и белый — нейтральные.

| Задача | Файл | Размер, px | Фон |
| --- | --- | --- | --- |
| Аватар: Telegram, VK, YouTube, WhatsApp, Instagram | [avatar-dark-400.png](social/avatar-dark-400.png) | 400×400 | #121212 |
| Аватар: Telegram, VK, YouTube, WhatsApp, Instagram | [avatar-dark-800.png](social/avatar-dark-800.png) | 800×800 | #121212 |
| Аватар: Telegram, VK, YouTube, WhatsApp, Instagram | [avatar-dark-1080.png](social/avatar-dark-1080.png) | 1080×1080 | #121212 |
| Аватар на белом | [avatar-light-1080.png](social/avatar-light-1080.png) | 1080×1080 | #FFFFFF |
| Аватар, основной: Telegram, VK, YouTube, WhatsApp, Instagram | [avatar-aurora-400.png](social/avatar-aurora-400.png) | 400×400 | аврора |
| Аватар, основной: Telegram, VK, YouTube, WhatsApp, Instagram | [avatar-aurora-800.png](social/avatar-aurora-800.png) | 800×800 | аврора |
| Аватар, основной: Telegram, VK, YouTube, WhatsApp, Instagram | [avatar-aurora-1080.png](social/avatar-aurora-1080.png) | 1080×1080 | аврора |
| Аватар для акций и промо | [avatar-uv-400.png](social/avatar-uv-400.png) | 400×400 | ультрафиолет |
| Аватар для акций и промо | [avatar-uv-800.png](social/avatar-uv-800.png) | 800×800 | ультрафиолет |
| Аватар для акций и промо | [avatar-uv-1080.png](social/avatar-uv-1080.png) | 1080×1080 | ультрафиолет |

Рекомендуемый размер: Telegram, VK, WhatsApp — 800; YouTube, Instagram — 1080; 400 — где ограничен вес файла.

## Превью ссылки — og/

Основные — на авроре и ультрафиолете, как в [галерее дизайн-системы](../../design-system/gallery/index.html). Версии на сплошном фоне сохранены.

| Задача | Файл | Размер, px | Фон |
| --- | --- | --- | --- |
| Превью ссылки (Open Graph) | [og-dark-1200x630.png](og/og-dark-1200x630.png) | 1200×630 | #121212 |
| Превью ссылки (Open Graph) | [og-light-1200x630.png](og/og-light-1200x630.png) | 1200×630 | #F3F5F2 |
| Превью ссылки FITSIZ.APP | [fitsiz-og-image-app.png](og/fitsiz-og-image-app.png) | 1200×630 | #121212 |
| Превью ссылки сайта (Open Graph), основное | [og-dark-aurora-1200x630.png](og/og-dark-aurora-1200x630.png) | 1200×630 | аврора тёмная |
| Превью ссылки каталога (Open Graph) | [og-light-aurora-1200x630.png](og/og-light-aurora-1200x630.png) | 1200×630 | аврора светлая |
| Превью ссылки FITSIZ.APP (Open Graph) | [og-app-uv-1200x630.png](og/og-app-uv-1200x630.png) | 1200×630 | ультрафиолет |

Подключение: `<meta property="og:image" content="https://…/og-dark-aurora-1200x630.png">`.

## Мастер-растры

Исходники, из которых собраны PNG и обведены SVG.

| Файл | Размер, px |
| --- | --- |
| [fitsiz-logo-color-on-dark-original.png](primary/fitsiz-logo-color-on-dark-original.png) | 6005×1947 |
| [fitsiz-logo-color-on-light-original.png](primary/fitsiz-logo-color-on-light-original.png) | 6004×1947 |
| [fitsiz-logo-mono-white-original.png](primary/fitsiz-logo-mono-white-original.png) | 6005×1946 |
| [fitsiz-company-color-on-light-original.png](company/fitsiz-company-color-on-light-original.png) | 3881×1730 |
| [fs-monogram-color-on-dark-original.png](monogram/fs-monogram-color-on-dark-original.png) | 2705×1834 |
| [fs-monogram-color-on-light-original.png](monogram/fs-monogram-color-on-light-original.png) | 2705×1834 |
| [fs-monogram-mono-white-original.png](monogram/fs-monogram-mono-white-original.png) | 2705×1833 |

Наблюдения по мастерам: чёрный цвет знака в файлах — `#000000`, в брендбуке основной чёрный — `#121212`. Зелёный лепесток в основном логотипе — `#42BA1A`, в монограмме и «fitsiz company» — `#32BD1C`. PNG-файлы оставлены как есть; в SVG цвета приведены к брендбуку.

Полный перечень с размерами — [manifest.json](manifest.json). Проверка: `python3 tools/build_brand_assets.py --check`.
