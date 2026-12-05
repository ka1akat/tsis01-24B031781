---
id: 4
date: 2026-12-06
tool: Claude (claude.ai chat with shell, browser and GitHub access)
model: Claude Opus 5.5
stage: debugging
---
## Prompt summary

On my laptop the cut-out name covered my head and the colours were not my palette. I reported both with a screenshot. Claude found the cause (on a short, wide screen the photo was 74% of the hero height and reached the letters), fixed it and measured the result at three screen sizes.

## Exact prompt

(attached: screenshot of the hero on my MacBook, and a second reference with a running italic line)

> 1. У нас же цветавая политра голубаю и коричневая же, еще надпись меня перекрывает

## Complete response

> Поняла, исправлю обе вещи:
> 1. Палитра голубой + коричневый. Розовый, жёлтый, зелёный и красный убираю. Буквы будут голубые, кремовые, коричневые и песочные, клетка на фоне светло-голубая, звезда голубая с коричневым пунктиром. Тёмный блок журнала и футер станут шоколадными, а не тёмно-синими/чёрными.
> 2. Имя перекрывает тебя. На твоём большом экране буквы крупнее, и фото поднимается до них. Сделаю так, чтобы фото всегда начиналось ниже букв, на любом размере экрана.
>
> А со второго референса возьму идею бегущей строки с курсивом и звёздочкой. Поставлю её полосой под первым экраном.
>
> (Claude changed the CSS variables and the SVG colours, limited the letter size to 6.6rem, set the photo height to `calc(100% - 300px)` and measured with a script:)
> ```
> 1210 650 en {'lettersBottom': 242, 'photoTop': 300, 'hscroll': False}
> 1920 1080 kk {'lettersBottom': 252, 'photoTop': 300, 'hscroll': False}
> 375 740 ru {'lettersBottom': 165, 'photoTop': 250, 'hscroll': False}
> ```
> Буквы теперь заканчиваются выше фото на всех размерах (например, на 1210 px буквы до 242 px, а фото начинается с 300 px).
>
> Исправила обе вещи, предпросмотр обновлён: палитра голубой + коричневый; имя больше не перекрывает тебя - фото теперь всегда начинается ниже букв, я проверила на размере твоего ноутбука, на большом мониторе и на телефоне; добавила бегущую строку из второго референса.

## Output used

- CSS changes in commit d06238f (`.collage__photo { height: calc(100% - 300px) }`, ransom letter size, palette variables).

## Problems found

- The first measurement of the photo top included the transparent area of the image, so Claude checked the screenshot as well to be sure the head (not only the image box) was below the letters.
- On mobile the "Work and Travel" note still touched the sleeve; it was moved lower.

## Changes made

- Note position on mobile adjusted (`.note--n5 { top: 520px }`).

## Verification sources

- Bounding boxes measured in Chrome at 1210x650 (my laptop), 1920x1080 and 375x740; screenshots of each size.
