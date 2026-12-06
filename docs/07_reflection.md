# Reflection (400-600 words)

## From first prompt to launch

My first prompt was very short: I sent a screenshot of the assignment and wrote "let's do this task". The AI could not start from that alone. It needed the assignment files, my real content and many decisions that only I could make: which school to name, which subjects to show, which photos are safe to publish, and how I want the site to look. The first working version came quickly, but it was a generic portfolio. It became my website only after many rounds of feedback.

The biggest changes happened in the design. I sent reference pictures one after another: a portfolio template, a scrapbook "about me" page, a dark page with a running line and a ribbon, and a camera with a film strip. The AI turned them into a collage with cut-out letters, a photo sticker, handwritten notes and a moving ribbon. Not every idea worked. The colours first came out pink and yellow, although my palette is light blue and brown. On my laptop the big name covered my face. The camera viewer cropped my tall photos so much that I was not visible, so I asked to go back to the 3D photo stack. I learned that a design must be checked on real screens and real photos, not only on the developer's screenshot.

## What I verified

I checked every fact on the site myself, and this was important. The AI wrote that I study Computer Science, but my programme is Information Systems. It also repeated DevOps everywhere, while my interests are wider: data, web development, QA and DevOps. These are exactly the "false claims" and "bias" risks from my privacy review, and they were found only because I read every sentence.

Privacy was checked before publishing. Grades, my phone number and documents are not on the site. Photos were saved again without location data, other people in the background were blurred or cropped, signatures on certificates were hidden, and the bonus amount on my Employee of the Month poster was cut off.

The technical checks were done with automated tests in a real browser: three-language switching, the checker markers, the mobile layout at 375 px, alt texts, broken links, keyboard access and an accessibility scan. The tests found real problems, for example horizontal scrolling on mobile, a missing icon file and HTML errors, and every fix was tested again. I also learned to treat the AI review critically: some suggestions were good, one had to be corrected because it would produce invalid HTML, and some I rejected.

## Remaining limitations

- Automated tests run only in Chrome; Safari and phones were checked by hand, by me and by a friend on her iPhone, whose test found a real lag on the subject cards.
- Without JavaScript the site shows only the English version.
- The page is long, and on slow mobile internet the photos need time to load.
- The review was done by the same AI that wrote the code, so I checked each finding with tools.

## Next improvement

Next, I want to add a projects page with screenshots and short case studies for each project, so recruiters can see what I really built. I already know HTML, CSS and JavaScript from my Web Development course, so I also want to maintain the site myself without AI: the structure is simple - one file for texts in three languages, one for styles and one for behaviour - so I can update texts and add new projects on my own.
