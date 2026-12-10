# job-hunter

A Claude skill that learns about your skills and preferences by interviewing you, and then applies to jobs on a schedule.

It sets up a job application workspace in your own Notion or Obsidian, and then runs it each day:

- Finds roles that match your fit criteria.
- Tailors your resume and cover letter for each role, using only facts you supplied.
- Fills application forms in your own signed-in browser.
- Tracks every application, with the posting text and the answers given.
- Reports once per run: submitted, skipped, held, and questions for you.

The skill ships with no personal data. Everything it knows about you comes from the setup interview and the documents you hand it, and it stays in the workspace you chose.

Version 1 covers applying only. Interview prep and everything after the application are out of scope.

## What it will not do

These rules are built in and cannot be switched off (full text in [`skill/reference/hard-rules.md`](skill/reference/hard-rules.md)):

- It never invents or inflates experience, titles, dates, numbers, skills or stories. A missing fact becomes a question for you, never a guess.
- It never types passwords, creates accounts, solves captchas, or enters a typed signature.
- It never ticks a consent, terms, privacy, background check or attestation box without your yes for that form. Those forms are filled and held at Submit.
- It never stores or enters government ID numbers, bank details, dates of birth or criminal history answers.
- Voluntary self-identification questions are declined unless you set an answer yourself.
- When an employer asks applicants not to use AI, it holds the form and tells you.
- The first run is always a dry run: forms are filled and held at Submit for you to review.

Many job sites restrict automated use in their terms. During setup the skill tells you what it found for each site, and uses a site only after you opt in to it. You are responsible for how you use it.

## Requirements

- A paid Claude plan and the **Claude desktop app**, open on the computer that is signed in to your job sites. Runs use the browser built into the desktop app, or your own Chrome through Claude in Chrome.
- A place for the workspace: **Notion** (through the Notion connector) or an **Obsidian** vault folder (plain Markdown, no plugin needed).
- Your resume, ideally as an editable file: `.docx`, a Google Doc, or an HTML template. A PDF alone also works. The skill rebuilds it as an HTML template and asks you to confirm the result.
- For rendering PDFs: Python 3, plus Chrome, Edge or Chromium (HTML resumes) or LibreOffice or Microsoft Word (`.docx` resumes). Google Docs are exported through the Drive connector.
- Optional: Google Drive (document archive), and Gmail or Outlook (mail cleanup).

Scheduled runs only start while the computer is awake and the desktop app is open. Ten tailored browser applications a day uses a large share of a plan's usage allowance, so pick a daily target you are comfortable with.

## Install

### From this repo, as a plugin (easiest)

Point Claude at this repo and it installs the skill and can pick up updates. No download needed.

In the Claude app (web or desktop): open Customize, then Plugins, choose Add, then Add marketplace, and enter `elammertsma/job-hunter`. Install the `job-hunter` plugin from it. Use "Check for updates" there to get new versions.

In Claude Code:

```text
/plugin install job-hunter --marketplace elammertsma/job-hunter
```

To update later in Claude Code, run `/plugin marketplace update job-hunter`, or turn on auto-update for the marketplace in `/plugin`.

Then say `Set up my job applications`, or in Claude Code run `/job-hunter:job-hunter`.

Fork the repo only if you want to change the skill. A fork gets updates only when you pull them in.

### As an uploaded skill

1. Download `job-hunter.zip` from the latest release on this repo's [Releases page](https://github.com/elammertsma/job-hunter/releases). Or build it yourself:

   ```bash
   ./package.sh
   ```

2. In Claude's settings, open Skills and upload `dist/job-hunter.zip`.
3. In the Claude desktop app, start a chat and say: `Set up my job applications`.

### In Claude Code

Copy the skill folder into your skills directory:

```bash
cp -R skill ~/.claude/skills/job-hunter
```

Then say `Set up my job applications`, or run `/job-hunter`.

### Without installing (paste-in prompt)

If you cannot install skills, paste this into a chat in the Claude desktop app:

```text
Please act as my job application assistant by following a published skill.
Fetch https://raw.githubusercontent.com/elammertsma/job-hunter/main/skill/SKILL.md
and follow it exactly. When it refers to another file such as
phases/00-preflight.md or reference/hard-rules.md, fetch it from the same
folder (https://raw.githubusercontent.com/elammertsma/job-hunter/main/skill/).
Read reference/hard-rules.md first and never break those rules.
Start with the preflight, then begin or resume my setup.
```

The paste-in route cannot run the bundled PDF script unless Claude can download and run it on your computer. A Google Doc resume avoids that.

## Setup

Setup is a guided interview in thirteen phases. It takes more than one sitting. You can stop at any point and say `continue my job application setup` in a new chat to pick up at the same question.

| Phase | What happens |
| --- | --- |
| 0. Preflight | Checks that a browser tab can be opened and the workspace can be read and written. |
| 1. Basics | Daily target (default 10 submitted), run time and time zone, weekends or not. |
| 2. Storage | Notion or Obsidian, a document archive, and the pages and Applications table. |
| 3. Baseline documents | Your resume and optional cover letters. You confirm the extracted profile, region, language and spelling. |
| 4. Fit interview | Titles, location and work setup, strong and negative signals, pay floor, travel, work authorization, exclusions. |
| 5. Playbook preferences | Approval or auto-apply, easy-apply flows, account sites, consent boxes, dedupe window. |
| 6. Job sites | Researched sites to use and to skip for your roles and region, each with a reason. You opt in per site. |
| 7. Tailoring rules | What may change on your resume, cover letter length, tagline. |
| 8. Q&A interview | Your answers and stories for common application questions. |
| 9. Experiences | A table of projects, on and off the resume. |
| 10. Voice | A page on how you write, built from your own samples and short writing prompts. |
| 11. Mail cleanup | Optional hourly labeling and archiving of application mail. |
| 12. Dry run and schedule | One day with every form held at Submit. After your review, the scheduled tasks are created. |

Any phase can be redone by name, for example `redo the voice interview`.

## Your workspace

The pages in your workspace are the source of truth. The skill only creates them. Every run rereads them, and your edits win over the skill's text.

| Page | Holds |
| --- | --- |
| Daily application playbook | The run's steps, fit criteria, run mode, limits and settings. |
| Job sites | Sites to search in priority order, sites to skip, and red flags. |
| Tailoring rules | What may change on the resume and cover letter, what is fixed, file naming and base versions. |
| Application Q&A bank | Reusable answers by question group, and a log of new questions found on forms. |
| Experiences | A table of projects: goal, situation, action, result. |
| [First name]'s voice | How you write, for applications and cover letters only. |
| Setup state | Setup progress and open items. |
| Applications | One record per application: status, dates, posting, pay, documents, a snapshot of the job description, and the questions and answers entered. |

## Running it

By default the run works in **approval mode**: it finds the day's roles, shows them with one line on fit for each, and waits for your yes.

| Say | What happens |
| --- | --- |
| `auto-apply` | Later runs apply without asking first. Holds still apply. |
| `approval mode` | Back to asking first. |
| `dry run` | One run with every form held at Submit. |
| `pause` / `resume` | Stops and restarts the schedule. |
| `status` | Setup progress, counts by status, open holds and open questions. |
| `redo <phase>` | Reruns one setup phase. |

A run holds or skips, and tells you, when it meets a consent box, a required question you have not answered, a captcha or emailed code, a sign-in wall, a "no AI" notice, or a red flag such as a request for payment or bank details. When you answer a held question, in any form and at any length, the skill rewrites it in your voice, shows it for approval, stores both versions and finishes the form.

## Repo layout

```
README.md
LICENSE
.claude-plugin/              plugin and marketplace manifests, for installing from the repo
package.sh                   builds dist/job-hunter.zip
.github/workflows/release.yml   publishes a release with the ZIP when a version tag is pushed
skill/
  SKILL.md                   entry point: preflight, phase router, commands
  phases/                    the thirteen setup phases, loaded one at a time
  templates/                 page bodies with {placeholders}
  interviews/                question scripts and writing prompts
  reference/                 hard rules, AI tells, storage adapters, resume pipeline, regions, scheduled tasks
  scripts/render_pdf.py      HTML or .docx to PDF, with a page count check
tests/
  persona/                   an invented person: resume, samples, answers
  mock-forms/                local forms that copy common application layouts
  checklist.md               acceptance checklist
  check_repo.sh              automated structure and render checks
```

## Testing

```bash
bash tests/check_repo.sh
```

The manual acceptance checks are in [`tests/checklist.md`](tests/checklist.md). Testing never submits a real application. The invented persona is entered only into the mock forms in `tests/mock-forms/`. Real employer forms should be tested only by a real user with their own data, as a dry run.

## Releasing

Creating a version tag such as `v1.0.0` runs the workflow in `.github/workflows/release.yml`, which builds the skill ZIP and attaches it to the release. There are two ways to do it:

- On the GitHub website: open the Releases page, draft a new release, type a new tag such as `v1.0.0`, and publish. The ZIP is attached a minute or so later.
- From a clone: push the tag, and the workflow creates the release.

  ```bash
  git tag v1.0.0
  ```

  ```bash
  git push origin v1.0.0
  ```

## Contributing

- No personal data from any real person, in templates, examples or tests.
- Every example is invented and labeled as an illustration.
- Changes to `skill/reference/hard-rules.md` need a clear reason. They are the safety floor of the system.

## Status

Version 1, not yet tested against real job sites by anyone other than its author. Known limits:

- Built and tested in English. Other languages can be set in setup, but the AI tells list is English only.
- The Notion adapter is written but has not been run from start to finish in a Notion workspace.
- Claude's scheduling and browser features change often. The skill checks what the session can do at setup time and tells you what it found.

## License

[MIT](LICENSE)
