---
id: 1
date: 2026-12-06
tool: Claude (claude.ai chat with shell, browser and GitHub access)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary

I shared a screenshot of the TSIS assignment in MS Teams and asked Claude to do the task with me. When Claude could not see the files, I attached the lesson PDF, the submission guide PDF and the repository template zip. Claude read all three and answered with the essence of the task, a plan for the day and the information it needed from me.

## Exact prompt

Message 1 (with a screenshot of the assignment page):

> Чат, давай эту задачу сделаем

Message 2 (attachments only): `Lesson 14 - Software Engineering - TSIS 01.pdf`, `TSIS #01 Submission Guide 1.pdf`, `tsis01-template 1.zip`.

## Complete response

Response to message 1:

> Давай! Но мне нужны сами файлы задания - на скриншоте видны только их названия, а их содержимое я не вижу. До твоего компьютера я сейчас тоже не могу достучаться: он, видимо, спит, офлайн или приложение Claude закрыто.
>
> Прикрепи сюда, пожалуйста, эти три файла (скачай их из Teams через «...» → «Скачать»): Lesson 14 - Software Engineering - TSIS 01.pdf - здесь само задание; TSIS #01 Submission Guide 1.pdf - правила оформления и сдачи; tsis01-template 1.zip - шаблон, который, скорее всего, нужно заполнить.
>
> Ещё полезно, если сможешь, вставь текстом или скриншотами вопросы из MS Forms. Оценка ставится только по этой форме, так что важно знать, какие поля в ней надо заполнить.
>
> Судя по описанию, порядок такой: сначала делаем задание по Lesson 14, потом оформляем его по Submission Guide, используя шаблон, и в конце обязательно заполняем форму. Без формы будет 0 баллов. Дедлайн сегодня в 23:59, времени хватит.

Response to message 2 (after reading the PDFs and unpacking the template):

> **Суть задания.** Нужно сделать личный сайт-портфолио о себе с помощью vibe-coding: AI генерирует код по твоему описанию, а ты проверяешь и дорабатываешь. Сайт должен быть на трёх языках (казахский, русский, английский) и выложен бесплатно на InfinityFree по HTTPS. Сам сайт - это только половина работы. Преподаватель оценивает инженерный процесс, и его надо доказать документами: требования, приватность, дизайн с UML, тесты, записи разговоров с AI, ревью кода и деплой. Всё это кладётся в публичный GitHub-репозиторий с фиксированной структурой. Сайт проверяет автоматический скрипт, поэтому в HTML обязательны метки вроде data-testid="lang-ru" и data-section="education". В конце ставишь тег v1.0 и заполняешь MS Form. Без формы будет 0 баллов.
>
> **План на сегодня (примерно 8-9 часов работы):** 1. Репозиторий tsis01-24B031781 - 15 мин. 2. T1-T3 документы: требования (8 FR, 6 NFR, 6 историй с критериями), приватность, дизайн, диаграммы - около 1,5 ч. 3. InfinityFree: аккаунт и поддомен заводим рано - 30 мин. 4. T4-T5 сайт - около 2-3 ч. 5. T6 тесты: минимум 12, плюс ручной тест с другим человеком - около 1 ч. 6. T7 AI-ревью: 3 принятых, 1 исправленный, 1 отклонённый совет - 30 мин. 7. T8 деплой и оформление - около 1,5 ч.
>
> Важно про честность: в правилах сказано записывать только реальные тесты, AI-обмены и чекпоинты.
>
> **Что мне нужно от тебя:** 1. Платформа. 2. Группа (Tue, 13 - 16?). 3. Контент для сайта: школа, 3-6 пройденных предметов, достижения, планы на будущее, контакты, фото. GPA на сайт не ставим: оценки публиковать запрещено. 4. Уже что-то начато?

## Output used

- The task breakdown into T1-T8 and the order of work.
- The list of required repository files and the checker markers.
- The decision not to publish grades or GPA.

## Problems found

- Claude first could not see the files and could not reach my computer; the files had to be attached manually.
- The time estimates were optimistic: the design took much longer because I changed it several times.

## Changes made

- I answered the questions and decided that Claude itself would be the vibe-coding platform ("я думала ты мне сделаешь").

## Verification sources

- The original PDFs: `Lesson 14 - Software Engineering - TSIS 01.pdf` (pages 17-35, eight assessed tasks and required content) and `TSIS #01 Submission Guide 1.pdf` (repository structure, file formats, checker rules).
