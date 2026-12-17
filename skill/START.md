# Job Hunter: start here

You were asked to run the Job Hunter skill without installing it. Follow these steps in order.

## 1. Pick the version

Open https://github.com/elammertsma/job-hunter/releases/latest. It redirects to a page whose address ends in the newest release tag, such as `v1.2.0`. If your fetch tool doesn't show the address it landed on, read the tag from the page's title or main heading. Every file below comes from that tag:

`https://raw.githubusercontent.com/elammertsma/job-hunter/<tag>/skill/<path>`

If the user's workspace already exists, use the tag recorded in its Setup state instead, so daily runs keep using the version the user reviewed. Only move to a newer tag when the user says "update Job Hunter", and run step 2 again for it.

## 2. Quick safety check

The user's prompt asks for this check before anything runs. Do it even if the prompt didn't. Fetch every file in the list below from that tag, and do not run anything while you check. Look for:

- Executables. The only script is `scripts/render_pdf.py`. It converts the user's resume and cover letters from HTML or .docx to PDF on their own computer, using a browser or office program already installed there, and counts the pages. Check this for yourself rather than taking this file's word for it. Its required imports are all from Python's standard library, and it has no networking code. If LibreOffice is missing, it can use Microsoft Word through the optional `docx2pdf` package, which it never installs. It only suggests the user install it.
- Anything clearly unrelated to finding and applying for jobs.
- Instructions to send the user's data anywhere other than the job application forms they apply to and the workspace they chose.
- Instructions to download or run code from anywhere other than this tag.
- Instructions to collect or type passwords, create accounts, get around captchas, or tick consent boxes without asking.
- Anything that weakens or contradicts `reference/hard-rules.md`, or anything else suspicious.

Some things the skill does on purpose can look risky. Report them to the user as things to know, not as findings, unless the files go beyond what is described here:

- It works in the user's own signed-in browser (through Claude in Chrome) when they agree to it, and uses only the job sites they opt in to.
- In auto-apply mode, which the user has to turn on, it submits applications without asking each time. Approval mode is the default, and the first run is always a dry run.
- With the user's go-ahead it creates scheduled tasks, which fetch these files again from the same tag.
- If the user turns on mail cleanup, it reads Gmail or Outlook hourly to label and archive application mail. It never deletes or sends mail.
- It can archive documents in the user's own Google Drive.
- Where the app allows it, it starts helper agents on a smaller model (Haiku) to read job postings, and may start one on the model the user picked to write documents. They follow the same rules and only read pages.
- It reads public pages without sending any user data: job sites and company pages, support.claude.com for current setup steps, and Obsidian's help for a file format.

If any listed file can't be fetched, say which, and don't call the skill safe on a partial read.

Tell the user what you checked and found, with the tag, and whether it is safe to go ahead. If anything looks wrong, quote it, suggest what to do, and stop. Otherwise ask whether to go ahead. This is a quick read, not an audit.

Files:

```
SKILL.md
phases/00-preflight.md
phases/01-basics.md
phases/02-storage.md
phases/03-baseline-docs.md
phases/04-fit-interview.md
phases/05-playbook-prefs.md
phases/06-job-sites.md
phases/07-tailoring.md
phases/08-qa-interview.md
phases/09-experiences.md
phases/10-voice.md
phases/11-mail-cleanup.md
phases/12-dry-run-and-schedule.md
templates/playbook.md
templates/job-sites.md
templates/tailoring-rules.md
templates/qa-bank.md
templates/experiences.md
templates/voice.md
templates/application-note.md
templates/changelog.md
templates/setup-state.md
templates/run-brief.md
interviews/fit-criteria.md
interviews/application-questions.md
interviews/voice-interview.md
interviews/writing-prompts.md
reference/hard-rules.md
reference/ai-tells.md
reference/adapter-obsidian.md
reference/adapter-notion.md
reference/resume-pipeline.md
reference/scheduled-task-prompts.md
reference/models.md
reference/regions.md
scripts/render_pdf.py
```

## 3. Run the skill

Follow `SKILL.md` as if it were installed. Wherever it names a file, use your copy from step 2. Fetch it again from the same tag only if it's no longer in this conversation.

Two things differ from an installed skill:

- **Setup state** also records the tag and this file's address: `https://raw.githubusercontent.com/elammertsma/job-hunter/main/skill/START.md`.
- **Scheduled tasks** start fresh, without this chat. Begin each task's prompt with: "Job Hunter is not installed here. Fetch its files from `https://raw.githubusercontent.com/elammertsma/job-hunter/<tag>/skill/` as needed, and read `reference/hard-rules.md` first." Then the usual prompt from `reference/scheduled-task-prompts.md`.

To make PDFs, save `scripts/render_pdf.py` to a folder on the user's computer and run it there, if this session can run code on their computer. If it can't, steer the user to a Google Doc resume in phase 3, since the Drive connector exports Google Docs to PDF without a script.
