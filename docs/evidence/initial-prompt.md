# Initial prompt and first usable output

Tool: Claude (claude.ai, model Claude Opus 5.5), chat session on 6 December 2026, 01:19-02:30 (UTC+5).

The site was not generated from one single prompt. The "initial prompt" was a short conversation in which I gave the assignment files, my content and a visual reference. My exact messages (original language, Russian/English mix) are below in order. Claude's questions between them are summarised in square brackets.

## Exact prompt messages

1. (screenshot of the TSIS assignment page in MS Teams) "Чат, давай эту задачу сделаем"
2. (attached: Lesson 14 - Software Engineering - TSIS 01.pdf, TSIS #01 Submission Guide 1.pdf, tsis01-template 1.zip)
3. [Claude asked which vibe-coding platform to use] "я думала ты мне сделаешь"
4. [Claude asked for group, school, subjects, achievements, plans, contacts, photo] (attached 3 images: Juz40 certificate, Juz40 weekly award slide, studio portrait)
   "Верно, Лицей "Zhibek zholy", city Shu, 2024 / какие предметы? / да, емплоуи оф зе монз, я еще тебе два сертификата отправлю / Да, девопс инжинер, работать в хорошем в айти компаний, поступить в магистратуру в китай / да хватит"
   "Нетнет чат, я тебе сама отправлю дизайн сайта"
5. [Claude proposed a list of subjects] "1 2 3 5 6 и Н факториал курс дата аналитика пж"
6. (attached: Juz40 letter of thanks GENIUS 2025)
7. (attached 3 design reference screenshots: a personal site template with a full-width hero photo, big serif name and pill labels, an "About me" block with photo and text, a light-blue band with round brand badges, a "video highlights" row, and a 3D photo-journal card stack)
   "на место видео хайлайтс пусть будут мои фоточки с Америки как на 3 скрине анимированные. Пока что давай это сделаем. Ты мне говори что не хватает"
8. (attached 2 more reference screenshots: three service cards on a blue background and a "Get in Touch" block with two tilted photos and a black footer)

The reference screenshots are not stored in this public repository because they contain another person's photos and brand logos. They are described in words above.

## First usable output

Commit "T4: first vibe-coded version of the site" contains the first usable output: `src/index.html`, `src/css/style.css`, `src/js/i18n.js`, `src/js/main.js`.

Screenshots of the first version (Kazakh language, before the USA photos were added):
- [first-output-desktop-kk.jpg](first-output-desktop-kk.jpg) - desktop 1366 px
- [first-output-mobile-kk.jpg](first-output-mobile-kk.jpg) - mobile 375 px

Problems already found by the first automated browser check on this output (details in docs/04_testing.md): horizontal scrolling at 375 px caused by the journal side cards, a 404 for the missing favicon, a blurry upscaled hero photo on desktop, a label covering the face on mobile, and white text on a white pill. All were corrected before the commit.
