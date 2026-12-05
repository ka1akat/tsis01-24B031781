---
id: 2
date: 2026-12-06
tool: Claude (claude.ai chat with shell, browser and GitHub access)
model: Claude Opus 5.5
stage: implementation
---
## Prompt summary

After the first version was built from my design references, I sent a new reference (a scrapbook "about me" page) and a photo, and asked for the first screen to look like it, for "Hi, I'm Karakat" to use the second photo, and for more animations.

## Exact prompt

(attached: screenshot of a scrapbook-style "about" page and my photo with roses)

> первая страница, для второй хай айм каракат, возьми вторую фоткe. И добавь анимаций пожалуйтса

## Complete response

> Классный референс, коллаж в стиле скрапбука! Вот как я его понимаю:
> - Первый экран: фон как тетрадь в клетку, имя из вырезанных цветных букв (каждая буква на своём кусочке бумаги), твоё фото вырезано как стикер с белой обводкой, вокруг рукописные подписи со стрелками и нарисованные дудлы (звёздочка, сердечки, самолётик)
> - «Hi, I'm Karakat!»: фото с розами
> - Анимации: буквы падают по одной, фото «приклеивается», стрелки рисуются, звезда крутится, карточки и кружки двигаются при наведении
>
> Чтобы не нарушить авторские права, ничего не копирую из референса: стикеры рисую сама в SVG, подписи будут только правдивые факты о тебе.
>
> (Claude then checked fonts for Kazakh letters - "Caveat (рукописный) и Rubik (для вырезанных букв) поддерживают все казахские буквы" - cut out the portrait with Pillow flood fill, blurred the other restaurant guests in the roses photo, wrote the collage HTML, the ransom-letter JavaScript and the CSS animations, tested in Chrome at 1366 px and 375 px, fixed notes hidden behind the photo on mobile, committed and republished the preview.)
>
> Готово, предпросмотр обновлён. Что поменялось:
> - Первый экран-коллаж: фон в клетку, слово «знакомьтесь / танысыңыз / about», имя из вырезанных цветных букв (падают по одной при загрузке, а при наведении мышкой покачиваются). Ты вырезана как стикер с белой обводкой. Вокруг рукописные подписи: DevOps, CS в КБТУ, домбыра, китайский, Work and Travel, магистратура в Китае, список DevOps-инструментов. Ещё стрелки, которые рисуются сами, крутящаяся розовая звезда, сердечки, самолётик, домбыра и нота.
> - About me: фото с розами. Гостей ресторана на фоне я размыла, чтобы их нельзя было узнать.
> - Ещё анимации: кружки предметов покачиваются, звезда в наградах мерцает, фото и карточки двигаются при наведении.
> - На телефоне подписей меньше и они уже, чтобы не залезать на фото. Если у человека в системе включено «уменьшить движение», анимации отключаются.

## Output used

- The collage hero: `src/index.html` (`.collage`), `src/css/style.css` (collage block and keyframes), `buildRansom()` in `src/js/main.js`, `src/assets/img/karakat-sticker.webp`, `src/assets/img/karakat-about.jpg`.
- Fonts Caveat and Rubik (checked for Kazakh letters with fontTools).

## Problems found

- The colours did not match my palette (pink, yellow, green); I asked for light blue and brown.
- On my laptop the big name covered my head.
- The notes said "CS" - my major is Information Systems.

## Changes made

- Palette changed to light blue and brown, photo moved below the letters (exchange 04), major corrected (exchange 05 and commit 5642e0e).

## Verification sources

- Screenshots from the automated browser at 1366 px and 375 px; my own check of the preview on my MacBook.
- fontTools check of the font files (all of ӘҒҚҢӨҰҮҺІ present in Caveat and Rubik).
