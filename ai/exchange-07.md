---
id: 7
date: 2026-12-06
tool: Claude (claude.ai chat with shell, browser and GitHub access)
model: Claude Opus 5.5
stage: debugging (content correctness)
---
## Prompt summary

The AI had written my major as Computer Science (from older information) and repeated DevOps in many places. I corrected the major to Information Systems and asked for a broader profile with data skills.

## Exact prompt

> Information Systems
> Имейл тоже как кнопочку добавь. ИС

and later:

> Почему везьде девопс, более обширно напиши, и еще данные добавь

## Complete response

> Поняла: Information Systems. Заменю специальность везде (на сайте на 3 языках и в документах) и сделаю email кнопкой.
>
> (Claude searched all files for "Computer Science", "CS student" and the Russian/Kazakh forms, replaced them in kk/ru/en, in the page title and meta description, in docs/01_requirements.md and docs/requirements.csv, checked that no old mention remained, and ran the browser checks.)
>
> Information Systems теперь везде: заголовок вкладки, коллаж («3rd-year IS student @ KBTU» / «Студентка 3 курса ИС в КБТУ» / «ҚБТУ, АЖ, 3-курс студенті»), бегущая строка, About, карточка KBTU, рукописное слово рядом с фото. Документы требований тоже исправлены. Email стал кнопкой рядом с LinkedIn и GitHub.
>
> Then: Поняла, сделаю шире и добавлю работу с данными: «Future DevOps engineer» → «Future IT engineer»; «My DevOps toolbox» → «My tech toolbox»: Python & SQL, Power BI, Angular + Django, Docker & Git; в About: «Работаю с данными в Python, SQL и Power BI, делаю веб-приложения на Angular и Django, а также изучаю DevOps и QA». DevOps остался только там, где это факт: предмет DevOps в списке пройденных и репозиторий devops-automation-scripts в проектах.

## Output used

- Commits 5642e0e, 2850041 and 852a8dc.

## Problems found

- A false claim produced by the AI (wrong major) - exactly the "false claims" risk from docs/02_content_privacy.md. It was caught only because I read the preview carefully.

## Changes made

- All texts corrected in three languages; the requirements and wireframes updated.

## Verification sources

- My own knowledge of my programme; the bio on my GitHub profile ("Information Systems Student @ KBTU"); `grep` over the repository showing no remaining "Computer Science" in site texts.
