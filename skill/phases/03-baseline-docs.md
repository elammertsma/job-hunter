# Phase 3: Baseline documents

Read `reference/resume-pipeline.md` and `reference/regions.md` first.

## 1. Ask for the resume

Recommend an editable source, in this order, and explain why: tailoring edits text in a copy, so the source must be editable.

1. A `.docx` file. Suggested first, works for most people.
2. A Google Doc, if they keep the resume in Drive and the Drive connector is available.
3. An HTML template. Gives the most layout control and is rendered to PDF. Good for designed resumes.
4. A PDF only, if they have no editable file. Explain what happens: you rebuild it as an HTML template, render a test PDF, and show both side by side. They confirm the match, or supply a corrected PDF or an editable file after the test run.

Store the file as the resume base, version 1.0, following the base rules in the pipeline reference. Never edit a base.

## 2. Ask for cover letters (optional)

"Do you have one or two cover letters you wrote and liked?" Store them as cover letter bases. They also feed the voice phase. Ask whether each was written with AI help.

## 3. Extract a profile and confirm it

Read the resume and letters. Draft a profile with only what the documents state:

- Full name, and the name to use on files.
- Contact details and links as written.
- Location as written.
- Each role: title, employer, dates, and each bullet with its numbers, exactly as written.
- Education, certifications, languages, skills and tools.

Show it and ask the user to confirm or correct. Rules:

- Do not normalize, round or "improve" anything. A number in the profile matches the document character for character.
- If two documents disagree (a date, a title, a figure), do not pick one. Ask.
- Anything a later phase will need that the documents do not state is listed as `to fill in`. Do not ask about all of it now. Phases 4, 8 and 9 collect it.
- Record the source of every item: the document's file name, or "user, <date>" for corrections.

## 4. Region, language and spelling

Propose from the resume, then confirm:

- Region for applications (country, and state or province where forms ask).
- Language of applications. This version is built and tested for English. If the user wants another language, say so plainly: drafts in other languages get less checking against the AI tells list, which is English only. Record the choice anyway.
- Spelling variant (for example US or UK English), date format and whether the document is called a resume or a CV, from `reference/regions.md`.

## 5. Write

- Base documents stored (Obsidian: `Base documents/`. Notion: the archive, linked from the Tailoring rules page).
- Profile: contact details go in the Application Q&A bank's "Contact, links and identity" section. Roles, bullets, education, certifications, languages, skills and tools go in its "Profile from base documents" section. Both seed Experiences in phase 9.
- Tailoring rules page: base names, versions, source type and page count of each base.
- Playbook Settings: region, language, spelling variant.
- Setup state updated. If the source was PDF only, add the open item "confirm the rebuilt resume template after the test render".
