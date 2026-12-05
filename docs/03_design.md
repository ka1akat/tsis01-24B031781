# Design

## Sitemap and wireframes

The site is one page, `index.html`, divided into eight sections. The navigation links jump to the sections with anchors (`#about`, `#education`, ...). Every section carries the `data-section` marker required by the automated checker.

- Sitemap: [diagrams/sitemap.mmd](diagrams/sitemap.mmd)
- Desktop wireframe: [diagrams/wireframe-desktop.svg](diagrams/wireframe-desktop.svg)
- Mobile wireframe (375 px): [diagrams/wireframe-mobile.svg](diagrams/wireframe-mobile.svg)

The first screen follows a second reference I chose (an "about me" scrapbook page): grid-paper background, the name made of cut-out paper letters, the portrait as a sticker, handwritten notes with hand-drawn arrows and doodles. The About block follows a third reference (a dark page with a huge running italic line and a ribbon across a framed photo): on a chocolate band a big running line says hello in three languages above my framed photo, with two striped light-blue ribbons that move across it and two handwritten words. The colour palette of the whole site is light blue and brown. The rest of the page follows the first reference (a personal portfolio template): pill-shaped labels, an "About me" block with a photo, light-blue bands with round badges and cards, a 3D photo-journal card stack, and a "Get in touch" block with two tilted photos above a black footer. I replaced the reference content with my own: the subjects became flip cards (badge and name on the front, description on the back), the video highlights became my USA photo journal as a 3D card stack (a camera-screen version was tried and rejected because it cropped the portrait photos too much), and the service cards became my projects.

## UML diagrams

All diagrams are editable Mermaid sources; GitHub renders them directly.

- Use-case diagram: [diagrams/use-case.mmd](diagrams/use-case.mmd) - actors Visitor/recruiter, Mobile visitor and Site owner, and what each can do.
- Sequence diagram: [diagrams/sequence-language.mmd](diagrams/sequence-language.mmd) - how the language is chosen on page load and switched by a click.
- Component diagram: [diagrams/component.mmd](diagrams/component.mmd) - files on the hosting and how they depend on each other, localStorage and external links.

## Architecture and page structure

The site is a static website: HTML, CSS and JavaScript files with no server code, no database and no build step. The browser downloads the files from InfinityFree over HTTPS and does all the work itself. Static files are enough because the site only shows information and has no login and no forms.

Files in `src/` (uploaded as they are to `htdocs`):
- `index.html` - semantic structure: `header`, `nav`, `main`, eight `section` elements, `article` for cards, `footer`. It also holds the English text as a default, so the page has a meaningful title and content even before JavaScript runs.
- `css/style.css` - all presentation (including the collage, doodle and letter animations): design tokens (colours, fonts) as CSS variables, layout with CSS Grid and Flexbox, responsive rules at 900 px and 720 px, animations, and `prefers-reduced-motion` support.
- `js/i18n.js` - content: one object `I18N` with three dictionaries `kk`, `ru`, `en` that use the same keys.
- `js/main.js` - behaviour, split into small parts: language switcher, cut-out name builder, mobile menu, 3D photo stack, subject flip cards, reveal-on-scroll.
- `assets/img`, `assets/fonts`, `assets/favicon.svg` - images (JPEG, compressed, no EXIF), self-hosted fonts (WOFF2), icon.

## Navigation

- Desktop: a fixed header with six section links and the three language buttons; it stays visible while scrolling.
- Mobile (up to 720 px): the links are hidden behind a menu button (`data-testid="menu"`, `aria-expanded`); the menu closes after a link is chosen or Escape is pressed. The language buttons stay visible in the header on every screen size, so the visitor never needs to open the menu to change language.
- A "Skip to content" link appears on keyboard focus; the footer has "Privacy" and "Back to top" links.

## Language switching

Each element with text has a key, for example `<h2 data-i18n="about.title">`. Attributes are translated with `data-i18n-alt`, `data-i18n-aria` and `data-i18n-content`.

When a language button (`data-testid="lang-kk|lang-ru|lang-en"`) is clicked, `setLang()` in `main.js`:
1. sets `<html lang>` to `kk`, `ru` or `en`;
2. sets `document.title` from `meta.title`;
3. replaces the text of every `[data-i18n]` element and the translated attributes (alt texts, aria-labels, meta description);
4. marks the active button with `aria-pressed="true"`;
5. saves the choice in `localStorage` under `site-lang`.

On page load the language is taken from `localStorage`; on the first visit it is taken from the browser language if it is kk, ru or en, otherwise English. All text is in UTF-8 (`<meta charset="utf-8">`).

## Storage

There is no server-side storage and no database. The only stored value is the chosen language, `site-lang`, in the visitor's own browser (`localStorage`). Access to `localStorage` is wrapped in `try/catch`, so the site still works when storage is blocked (for example in some private modes). Source files are stored in the public GitHub repository, which is also the backup.

## Design decisions and trade-offs

Decision 1 - one page with sections instead of several HTML pages.
Chosen because the content is short, the visitor can scroll through everything, the language buttons and the checker markers exist only once, and there is only one file to translate and test. Trade-off: the page is long and loads all images at once; this is reduced with `loading="lazy"` on images below the hero. Separate pages would give separate URLs for each topic, which is better for sharing a specific section, but anchors (`#projects`) cover most of that need.

Decision 2 - translations in a JavaScript dictionary instead of three copies of the HTML (`/kk/`, `/ru/`, `/en/`).
Chosen because the structure is written once, so the three versions cannot drift apart, and switching does not reload the page. The automated check that every key exists in all languages is simple. Trade-off: without JavaScript, only the English default text is shown, and search engines index mainly the English version. Separate HTML files per language would work without JavaScript but would triple the maintenance.

Decision 3 - self-hosted fonts instead of Google Fonts.
The first choice for the headings, Playfair Display (as in the reference), has no Kazakh letters (Ә, Ғ, Қ, Ң, Ө, Ұ, Ү, Һ, І); I checked the font files with fontTools. Cormorant Garamond and Source Sans 3 contain all of them. The fonts are copied into the site, so there is no request to a third-party server (better privacy and no dependency). Trade-off: about 240 KB of font files in the repository and on the hosting.

Decision 4 - the cut-out name is built by JavaScript from the translated text.
The ransom-note letters are not images: `main.js` splits the current name ("Karakat", "Каракат" or "Қарақат") into letters and gives each letter a colour, font and tilt from a fixed list. So the name is real text, it changes with the language, and the heading keeps the whole word in `aria-label` for screen readers. Trade-off: without JavaScript the name is shown as plain text, and the fixed tilts mean every visit looks the same (chosen on purpose, so screenshots and tests are repeatable).

Decision 5 - the portrait as a cut-out sticker in the hero.
The first version stretched the 784 px studio photo across the screen and it looked blurry; then it was shown at natural size on the right. In the final design the background of the photo was removed (flood fill from the edges, in Python with Pillow) and the result is a 37 KB WebP sticker with a white outline. Trade-off: the edge of the cut-out is not as perfect as a manual cut in an image editor, but it is reproducible and small.

## Reused components

No UI framework or JavaScript library is used; all HTML, CSS and JavaScript were written for this site with the help of Claude and checked by me. Reused items are only the two fonts (SIL Open Font License 1.1, from the @fontsource npm packages). The full list with sources, owners and licenses is in [../LICENSES.md](../LICENSES.md).
