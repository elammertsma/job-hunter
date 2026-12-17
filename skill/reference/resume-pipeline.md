# Resume and cover letter pipeline

Tailoring needs an editable source. The user's choices on the Tailoring rules page win over the defaults here. The truth rules in `hard-rules.md` do not bend.

## Sources

| Source | Recommended for | How tailoring works |
| --- | --- | --- |
| .docx | Most users. Suggested first. | Copy the base, edit text in the copy, convert to PDF. |
| Google Doc | Users who keep their resume in Drive. | Copy the doc through the Drive connector, edit the copy, export to PDF. |
| HTML template | Designed resumes, or users who want more layout control. | Copy the base HTML, edit text, render to PDF. |
| PDF only | Users with no editable file. | Rebuild the PDF as an HTML template, render a test PDF, and show both side by side. The user confirms the match, or supplies a corrected PDF or an editable file after the test run. |

### Rebuilding a PDF as an HTML template

1. Read the PDF's text and look at its pages.
2. Write one self-contained HTML file (inline CSS, no remote fonts or images, `@page` size set to the original's paper size) that reproduces the layout and contains the text exactly: every word, number, date and link as in the PDF. Do not fix, reword or reorder anything in this step.
3. Render it and compare with the original: same page count, same content on each page, close visual match.
4. Show the user both files. Until they confirm, the template is not a base, and nothing tailored from it is sent.
5. Once confirmed, store it as the resume base with the next version number, and keep the original PDF beside it.

## Rules for every source

- Base files are never edited or overwritten. Tailoring always works on a copy of the current base, never on an earlier tailored copy.
- Bases carry a version number and no company name, for example `<Full name> - Resume base v1.0.docx`. A new base gets a higher number and is used from then on.
- Tailored files are named `<Full name> - Resume - <Company> <Role>.pdf` and `<Full name> - Cover Letter - <Company> <Role>.pdf`.
- After rendering, check the page count against the base, and look at the rendered pages. Nothing cut off, nothing crowded. If the tailored copy runs over, shorten wording within the allowed changes. Do not shrink fonts or margins.
- Keep the tailored editable copy (HTML or .docx) with the application: in Obsidian in the application folder's `Working files`, otherwise in the archive beside the PDF.
- In an HTML copy, set `<title>` to `<Full name> - Resume` (or `- Cover Letter`). The title becomes the PDF's document title, which the employer can see.
- Before attaching, compare every number, date, title and employer in the tailored file with the base. They must match exactly.

## Rendering

`scripts/render_pdf.py` converts and checks:

```
python3 scripts/render_pdf.py --check
python3 scripts/render_pdf.py "<tailored copy>.html" "<output>.pdf" --expect-pages 2
python3 scripts/render_pdf.py "<tailored copy>.docx" "<output>.pdf" --expect-pages 1
```

- HTML needs Chrome, Edge or Chromium installed. .docx needs LibreOffice, or Microsoft Word with the `docx2pdf` Python package.
- `--check` lists what is present and what is missing. Preflight runs it.
- With `--expect-pages N` the script exits with an error if the page count differs.
- The script only renders. Looking at the pages is still your job: open the PDF or take a screenshot of each page.
- Google Docs are exported to PDF through the Drive connector, with no local converter. Count the pages of the export the same way (`--count-pages <file.pdf>`).

Editing a .docx copy: change text inside the existing runs so the styles survive. Use a docx skill or library if the session has one. Do not rebuild the document from scratch.

## Default tailoring rules

These fill the Tailoring rules page. Setup asks the user to confirm or change each group.

- **Allowed on the resume:** the summary, the tagline under the name, bullet wording, bullet order within a role, dropping a weaker bullet for a stronger match, and the order of skills.
- **Fixed:** header and contact details, design, section order, job titles, employers, dates, education and quotes from other people.
- **Truth:** tailoring means rewording, reordering and choosing emphasis. Every number matches its source exactly. If a posting asks for something the user lacks, leave it out and note the gap in Comments.
- **Posting terms:** use the posting's own terms where they truthfully describe the user's work. No buzzwords the posting does not use.
- **Cover letter:** one page, first person. Length is a setup question, default 150 to 200 words. Address a named hiring manager when the posting or company site names one. The opening is specific to the company, and the middle picks two or three proof points for the posting's top needs. No placeholder may remain in what is sent.
- **Tagline:** optional, asked in setup. If used, it is one plain line above the letter.
- **Voice check:** before any letter or answer is attached, check every line against the voice page (read it first if it isn't in this run's conversation yet).

Note the two rules about posting language, which work together: on the resume, a posting's term may replace the user's term for the same real thing (the posting says "roadmap", the base says "product plan"). In letters and answers, do not lift the posting's phrases or sentences. Say the idea in the user's plain words.

## Cover letters

- Write the letter fresh for each role from the Q&A bank, Experiences and the voice page. A cover letter base supplies the layout and the user's sound, not sentences to reuse blindly.
- Layout comes from the cover letter base if there is one. Otherwise use a plain letter layout that matches the resume's fonts.
- Write the letter in a format the render script takes: HTML, or .docx when the bases are .docx (a Google Doc when the bases are Google Docs). Then render and check it like the resume: one page.
- Where a form has a text box in place of an upload, paste the letter as plain text.

## Optional: live numbers

Off unless the user turned it on in phase 7. Some users cite figures that change, such as users of a product they run. If the user has such a figure and a connected source for it, the run refreshes it once per day before the first application. It changes only the numbers and their dates, in a new base version, and logs the old and new values. If the source cannot be read, the last confirmed figure stays, with its date.
