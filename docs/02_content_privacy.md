# Content, privacy and ethics

## Content inventory (kk, ru, en)

All texts live in one file, `src/js/i18n.js`, with the same keys in three blocks: `kk`, `ru` and `en`. Every key exists in all three languages; this is checked automatically (see docs/04_testing.md, test T-12). The inventory below lists what is published, where it comes from and who owns it.

Text content (author and owner: Karakat Zhaslan; written with help from Claude and reviewed by me):
- Navigation labels, button labels, menu and language-group labels (`nav.*`, `menu`, `langs`, `skip`).
- Hero: name, two short tags (`hero.*`).
- About me paragraph (`about.*`).
- Education: KBTU, Lyceum "Zhibek Zholy", Shu, and the Informatics and Mathematics track at Juz40 (`edu.*`).
- Subjects: six subjects with short descriptions (`subj.*`).
- Activities: three achievements, six hobbies (`act.*`).
- USA journal: title, short text, six photo descriptions (`journal.*`).
- Projects: three projects (`proj.*`).
- Plans: three goals (`plans.*`).
- Contact text with email, and a one-line privacy statement in the footer (`contact.*`, `privacy.*`).
- Page metadata: title and meta description (`meta.*`).

Images (all photos show me; I am the owner of the personal photos):
- `karakat-sticker.webp` - studio portrait, background removed so it looks like a sticker. Owner: Karakat Zhaslan. Taken at a photo session for my personal use; I use it with my own consent.
- `karakat-about.jpg` - photo with flowers in a restaurant. Owner: Karakat Zhaslan. Other guests in the background were blurred so they cannot be recognised.
- `usa-1.jpg` to `usa-6.jpg` - my photos from summer 2026 in the USA (New York and the ocean coast). Owner: Karakat Zhaslan. Strangers in the globe photo were cropped out; other passers-by are small and not identifiable.
- `juz40-employee-of-month.jpg` - Juz40 "Employee of the Month" poster with my photo, name and position. Issued about me by Juz40; the bonus amount printed at the bottom was cropped out.
- `cert-juz40-curator.jpg` - certificate from Juz40 online education centre. Issued to me; signatures of the two signers were blurred.
- `cert-genius-2025.jpg` - letter of thanks from Juz40 (GENIUS 2025). Issued to me; the signature was blurred.

Other assets:
- Fonts Cormorant Garamond, Source Sans 3, Caveat and Rubik - SIL Open Font License 1.1, self-hosted from the @fontsource npm packages (see LICENSES.md).
- `favicon.svg`, the hero doodles (stars, hearts, paper plane, dombyra, music note, arrows, tape) and the coloured project-card pictures - drawn in CSS/SVG for this site, owner Karakat Zhaslan.
- No icons, logos or images from other websites are used. Brand names (LinkedIn, GitHub) are written as plain text links, not logos.

## Public / private / omitted

Public (shown on the site):
- Full name, the university and the major, year of study, the lyceum and the town Shu, graduation year 2024.
- Completed subjects and the N-Factorial course, without grades.
- Achievements at Juz40 and the two certificates (signatures hidden).
- Hobbies, career and study plans.
- Professional links: LinkedIn and GitHub, and my email address (karakatzaslan@gmail.com) - I decided to publish it so recruiters can write to me directly.
- Personal photos listed above.

Private (exists, but not published):
- Student ID - used only in the repository name and in the submission form, because the course requires it. It is not shown on the website.
- Names of my employers and the exact town where I worked in the USA.

Omitted (never published anywhere):
- Phone number, home address, date of birth.
- GPA, grades and transcripts.
- The bonus amount on the Employee of the Month poster (financial information).
- Passport, visa and other documents.
- The Juz40 weekly award slide: it shows another person's name on top of my photo and attendance statistics of my students' group, so it was not used.
- A photo in a cafe that I first used for About me: replaced by a better one.
- The design reference screenshots: they contain another person's photos and brand logos.

## Permissions

- All photos show only me; people in the background were cropped out, blurred or are too small to be recognised, so no permission from other people was needed.
- The certificates are documents issued to me. They contain the names of the people who signed them as officials of Juz40 (a public role); their handwritten signatures were blurred.
- No information about other people (classmates, teammates, family) is published. The team project card names no team members.

## Risk assessment: oversharing, copyright, false claims, bias, account security

Oversharing. A personal site can reveal more than intended, for example the location from photo metadata (EXIF). Measures: every image was re-saved as a new JPEG without EXIF, the classification above was done before publishing, there is no phone number or address, and the private photos are simply not uploaded (the site has no login, so nothing private may be stored on it).

Copyright. Third-party photos, logos and fonts can be protected. Measures: only my own photos are used; fonts are under the SIL Open Font License; the visual reference was used only as inspiration (layout ideas) and none of its images were copied; brand names are text, not logos. Every reused item is listed in LICENSES.md.

False claims. AI-generated text tends to exaggerate ("expert", "passionate leader"). Measures: I checked every sentence against facts; courses that are still in progress are marked "current semester"; projects are described by what they really do; no grades or numbers that I cannot prove.

Bias in generated text. The AI could use stereotypes or a too-formal or too-promotional tone, and translations could be uneven between languages. Measures: neutral, factual wording; the same structure in all three languages; I reviewed the Kazakh and Russian texts myself.

Account security. The site is connected to my GitHub, InfinityFree and Claude accounts. Measures: no passwords, tokens or FTP credentials in the repository or in its history (checked with a search over the whole git history, see docs/04_testing.md); the AI tool writes to GitHub only through the official Claude GitHub App, whose access can be revoked at any time in the GitHub settings; the InfinityFree password is not written down anywhere in the project.

## Contact method

Visitors contact me by email, through LinkedIn messages or on GitHub. The email is a separate Gmail address that I use for study and job search, not a private or family address, and Gmail filters spam; the phone number is not published. There is no contact form, so the site does not collect or store any visitor data. Risk accepted: a published email can receive spam; if that becomes a problem I can replace it with a LinkedIn-only contact.
