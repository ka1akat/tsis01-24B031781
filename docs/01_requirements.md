# Requirements baseline

The full list of requirements with stable IDs is in [requirements.csv](requirements.csv): 10 functional requirements (FR-01 to FR-10), 7 non-functional requirements (NFR-01 to NFR-07), 8 user stories (US-01 to US-08) and 9 acceptance criteria (AC-01 to AC-09) in Given / When / Then form.

## Target audience

- Recruiters and IT companies looking for interns, especially for DevOps and backend roles.
- KBTU teachers and classmates who want to see my studies and projects.
- Kazakh-, Russian- and English-speaking visitors, on desktop and on mobile phones.

## User goals

- Quickly understand who I am: a 3rd-year Information Systems student at KBTU.
- See my education, completed subjects, projects and achievements.
- Find out my career plans (DevOps engineer, master's degree in China).
- Contact me through professional links without seeing my private data.
- Read everything in their own language: Kazakh, Russian or English.

## Scope

A static, one-page personal website with these sections: intro, education, subjects, activities, projects, plans, contact and privacy. Three full language versions are switched on the same page with a language selector. The site is hosted on InfinityFree with HTTPS.

## Constraints

- Free tools only: InfinityFree hosting and free subdomain, a free AI assistant, a public GitHub repository.
- Static files only (HTML, CSS, JavaScript); InfinityFree free hosting does not need a build step.
- Deadline: 6 December 2026, 23:59 (UTC+5).
- The repository is public, so no secrets or private data may be committed.
- The page must contain the markers required by the automated checker (data-testid for language buttons and menu, data-section for content blocks).

## Risks

- AI-generated text may contain false or exaggerated claims, which would make the site misleading. Response: I review every sentence against real facts.
- The Kazakh translation may be incorrect, which counts as an incomplete requirement. Response: I check the Kazakh text myself.
- InfinityFree SSL may be slow to activate, so the site would not be on HTTPS. Response: I create the hosting account early in the day.
- Personal data may be overshared. Response: every detail is classified in 02_content_privacy.md before it is published.
- The deadline is tight, so some tasks may stay unfinished. Response: two short iterations, high-priority items first.

## Exclusions

- No login or authentication (has_auth = false), so no private area and no private photos.
- No contact form or database; contact is through LinkedIn and GitHub links.
- No grades, GPA, phone number, home address or documents.
- No paid domain or paid hosting.

## Backlog and iterations

Iteration 1 (must have, priority high): FR-01, FR-02, FR-03, FR-04, FR-05, FR-06, FR-08, NFR-01, NFR-04, NFR-05, NFR-07 and user stories US-01 to US-05.

Iteration 2 (improvements): FR-07, FR-09, FR-10, NFR-02, NFR-03, NFR-06 and user stories US-06 to US-08; fixes found during testing and the agentic review.

Changes after supervision checkpoints are recorded in [08_checkpoints.md](08_checkpoints.md).
