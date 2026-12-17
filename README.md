# Job Hunter
*The self-teaching job-hunting skill for Claude*

Job candidates pour hours into crafting and perfecting individual job applications or hopelessly spam their resumes across hundreds of job posts in the hopes of getting a single interview. Meanwhile, the hiring side has been increasingly adopting AI to filter candidates without a human ever seeing their work.

Job Hunter flips the script and takes the grunt work out of applications by learning about you, your principles and your work history, filling out all the details unassisted and then having you answer open questions once so that it can fill in every application with high-quality answers you would give yourself, rooted in your experience without making anything up. As an added bonus, it optionally archives rejection emails so you can focus on the positive.

It starts with the training wheels on so you can test it, see how it works, teach it more about you and, when you trust it, let Job Hunter start tailoring cover letters and smashing through job boards on your behalf.

Honest applications, automagically submitted.

## What it does

Job Hunter runs from the Claude desktop app:

- It runs setup once, interviewing you to get to know you, your preferences, your writing style and stories that matter. **This can take up to 2 hours, one time,** as you provide necessary information.

Then it runs daily at the time you specify, on your local computer:
- It finds roles that match what you told it you're looking for.
- It tailors your resume and cover letter for each role, using only facts you gave it.
- It fills out application forms in your own browser, where you're already signed in to your job sites.
- It keeps a record of every application, including the full job posting and every answer it entered.
- It sends you one report per run: what it submitted, what it skipped and why, what it's holding for you, and any new questions.

Everything lives in your own Notion workspace or Obsidian vault. The skill itself ships with no personal data, so everything it knows about you comes from the setup interview and the documents you give it.

For now it stops at the application. Interview prep and everything after that aren't part of version 1.

## What it won't do

I built these rules in on purpose, and you can't switch them off through chat (but some of them you can by editing the skill while others Claude will also outright refuse). The full list is in [`skill/reference/hard-rules.md`](skill/reference/hard-rules.md).

- It never makes up or inflates anything: experience, titles, dates, numbers, skills or stories. When it's missing a fact, it asks you.
- It never types a password, creates an account, solves a captcha or signs anything for you.
- It never ticks a consent, terms, privacy, background check or attestation box without your yes for that specific form. It fills in the rest of the form and holds it at Submit.
- It never stores or enters government ID numbers, bank details, dates of birth or criminal history.
- It declines voluntary self-identification questions unless you've set an answer yourself.
- If an employer asks applicants not to use AI, it leaves the form alone and tells you.
- The first run is always a dry run. It fills in every form and holds each one at Submit, so you can check its work before anything goes out.

A lot of job sites restrict automated use in their terms. During setup, Job Hunter tells you what it found for each site and only uses the sites you opt in to. You're responsible for how you use it.

## What you need

- A paid Claude plan and the **Claude desktop app**, open on the computer where you're signed in to your job sites.
- Ideally, **Claude in Chrome**, so Job Hunter can work in your own Chrome, where you're already signed in to the job sites you use. Setup checks for it first and explains how to set it up. If you'd rather not, it falls back to the browser built into the desktop app. That one starts with no sign-ins, so sites that need you to be signed in to search or apply won't work until you sign in to them there yourself, and some boards may block it or throw more bot checks at it.
- A place for your workspace: **Notion** (through the Notion connector) or an **Obsidian** vault folder. Obsidian only needs plain Markdown files, no plugins.
- Your resume. An editable file works best: a `.docx`, a Google Doc or an HTML template. A PDF works too. Job Hunter rebuilds it as an HTML template and asks you to check the result.
- To turn resumes into PDFs: Python 3, plus Chrome, Edge or Chromium for HTML resumes, or LibreOffice or Microsoft Word for `.docx` resumes. Google Docs export through the Drive connector, so they don't need any of that.
- Optional: Google Drive to archive your documents, and Gmail or Outlook to clean up application mail.

Scheduled runs only start while your computer is awake and the desktop app is open. Keep an eye on usage too. Ten tailored applications a day in a browser takes a big bite out of a plan's allowance, so pick a daily target you're comfortable with. To keep the cost down, Job Hunter reads job postings with Haiku, which is quick, accurate and cheap, and saves the bigger model you pick during setup (Fable is recommended) for tailoring your resume and cover letters. Where the app doesn't let it start helper agents, everything runs on the session's own model instead.

## Install

### With a prompt (easiest)

Paste this into a chat in the Claude desktop app:

```text
I want to use this Job-Hunting skill. Follow these steps:
1. Read https://raw.githubusercontent.com/elammertsma/job-hunter/main/skill/START.md and the skill files it lists. Don't run anything yet.
2. First, check the files for anything unsafe: executables, functionality clearly unrelated to job-hunting, sending my data anywhere other than the job applications and the workspace I choose, running code from anywhere else, collecting or typing my passwords, creating accounts, or anything else suspicious.
3. Then tell me if it is safe to proceed with using this skill or, if unsafe, what you found and suggestions of what to do.
4. Only follow START.md after I say go ahead.
```

Claude checks the skill before it does anything, tells you what it found, and waits for your go-ahead. It uses the latest release, and it keeps using that version until you say `update Job Hunter`. Then it checks the new version the same way.

One limit: turning your resume into a PDF needs Claude to run a small script on your computer. If it can't, it'll suggest keeping your resume in a Google Doc, which it can export to PDF without the script.

### From this repo, as a plugin

Point Claude at this repo and it installs the skill and can pick up my updates. No downloads needed.

In the Claude app (web or desktop): open Customize, then Plugins, choose Add, then Add marketplace, and enter `elammertsma/job-hunter`. Install the `job-hunter` plugin from there. To get new versions, use "Check for updates" in the same place.

In Claude Code:

```text
/plugin install job-hunter --marketplace elammertsma/job-hunter
```

To update later in Claude Code, run `/plugin marketplace update job-hunter`, or turn on auto-update for the marketplace in `/plugin`.

Then say `Set up my job applications`, or in Claude Code run `/job-hunter:job-hunter`.

Only fork the repo if you want to change the skill. A fork only gets my updates when you pull them in.

### As an uploaded plugin

Download `job-hunter-plugin.zip` from the latest release on the [Releases page](https://github.com/elammertsma/job-hunter/releases). In the Claude app, open Customize, then Plugins, choose Add, then Upload plugin, and pick the ZIP. This route doesn't update itself, so upload the new ZIP when there's a new release.

### As an uploaded skill

1. Download `job-hunter.zip` from the latest release on the [Releases page](https://github.com/elammertsma/job-hunter/releases), or build it yourself:

   ```bash
   ./package.sh
   ```

2. In Claude's settings, open Skills and upload `job-hunter.zip`.
3. In the Claude desktop app, start a chat and say `Set up my job applications`.

### In Claude Code, without the plugin

Copy the skill folder into your skills directory:

```bash
cp -R skill ~/.claude/skills/job-hunter
```

Then say `Set up my job applications`, or run `/job-hunter`.

## Setup

Setup is an interview in thirteen phases, and it takes more than one sitting. You can stop whenever you want. Say `continue my job application setup` in a new chat and it picks up at the same question.

| Phase | What happens |
| --- | --- |
| 0. Preflight | Checks for your own browser first, explains why it's the better choice, and falls back to the built-in browser if you say no. Also checks that it can read and write your workspace. |
| 1. Basics | Your daily target (10 submitted applications by default), run time and time zone, and whether to run on weekends. |
| 2. Storage | Notion or Obsidian, where to archive documents, and creating the pages and the Applications table. |
| 3. Baseline documents | Your resume and, if you have them, cover letters. You confirm the profile it pulls out, plus your region, language and spelling. |
| 4. Fit interview | Titles, location and work setup, what makes a role a good or bad fit, your pay floor, travel, work authorization and companies to skip. |
| 5. Playbook preferences | Approval or auto-apply, easy-apply flows, sites that need an account, consent boxes, how long to wait before reapplying to the same job, which model writes your documents, and whether runs check your pages for changes. |
| 6. Job sites | Sites to use and to skip for your roles and region, each with a reason. You opt in to each site. |
| 7. Tailoring rules | What it may change on your resume, how long your cover letters should be, and whether to use a tagline. |
| 8. Q&A interview | Your answers and stories for common application questions. |
| 9. Experiences | A table of your projects, on and off your resume. |
| 10. Voice | A page on how you write, built from your own writing samples and a few short writing prompts. |
| 11. Mail cleanup | Optional hourly labeling and archiving of application mail. |
| 12. Dry run and schedule | One day with every form held at Submit. Once you've reviewed it, it creates the scheduled tasks. |

You can redo any phase by name, for example `redo the voice interview`.

## Your workspace

The pages in your workspace are the source of truth. Job Hunter only creates them. Every run reads them fresh (or, if you chose to tell Job Hunter about changes, a shorter Run brief it rebuilds when you do), and when you edit a page, your edit wins over anything in the skill.

| Page | What's on it |
| --- | --- |
| Daily application playbook | The run's steps, your fit criteria, the run mode, limits and settings. |
| Job sites | Sites to search in priority order, sites to skip, and red flags. |
| Tailoring rules | What may change on your resume and cover letter, what stays fixed, file names and base versions. |
| Application Q&A bank | Your answers, grouped by question type, and a log of new questions it found on forms. |
| Experiences | A table of your projects: goal, situation, action and result. |
| [First name]'s voice | How you write, for applications and cover letters only. |
| Setup state | Where you are in setup, and anything still open. |
| Run brief | Only if you chose to tell Job Hunter about changes: a shorter copy of the playbook, job sites, tailoring rules and voice pages that runs read instead. |
| Applications | One record per application: status, dates, posting, pay and documents, a copy of the job description, and every question and answer it entered. |

## Running it

By default it runs in **approval mode**: it finds the day's roles, shows you each one with a line on why it fits, and waits for your yes.

| Say | What happens |
| --- | --- |
| `auto-apply` | Later runs apply without asking you first. Holds still apply. |
| `approval mode` | Back to asking you first. |
| `dry run` | One run with every form held at Submit. |
| `pause` / `resume` | Stops and restarts the schedule. |
| `use my browser` / `use the built-in browser` | Switches which browser the runs use. |
| `I changed <page>` | If you chose to tell Job Hunter about changes, it picks up your edits to that page. |
| `status` | Where setup stands, how many applications are in each status, and any open holds and questions. |
| `redo <phase>` | Reruns one setup phase. |

When it runs into a consent box, a required question you haven't answered, a captcha or an emailed code, a sign-in wall, a "no AI" notice, or a red flag like a request for money or bank details, it holds or skips that application and tells you. You can answer a held question however you like and at any length. Job Hunter rewrites your answer in your voice, shows it to you for approval, saves both versions and finishes the form.

## Repo layout

```
README.md
LICENSE
package.sh                      builds the skill ZIP and the plugin ZIP in dist/
.claude-plugin/                 plugin and marketplace manifests and the icon
.github/workflows/release.yml   attaches both ZIPs to a release when a version tag is created
assets/icon.svg                 source of the plugin icon
skill/
  START.md                      entry point for the prompt route: version, safety check, then SKILL.md
  SKILL.md                      entry point: preflight, phase router and commands
  phases/                       the thirteen setup phases, loaded one at a time
  templates/                    page bodies with {placeholders}
  interviews/                   question scripts and writing prompts
  reference/                    hard rules, AI tells, storage adapters, resume pipeline, regions, scheduled tasks, models
  scripts/render_pdf.py         HTML or .docx to PDF, with a page count check
tests/
  persona/                      a made-up person: resume, writing samples and answers
  mock-forms/                   local forms that copy common application layouts
  checklist.md                  acceptance checklist
  check_repo.sh                 automated structure and render checks
```

## Testing

```bash
bash tests/check_repo.sh
```

The manual acceptance checks are in [`tests/checklist.md`](tests/checklist.md). Testing never submits a real application. The made-up persona only goes into the mock forms in `tests/mock-forms/`. Only test real employer forms with your own data, as a dry run.

## Releasing

Creating a version tag such as `v1.1.0` runs the workflow in `.github/workflows/release.yml`. It builds `job-hunter.zip` and `job-hunter-plugin.zip` and attaches both to the release. You can do it two ways:

- On the GitHub website: open the Releases page, draft a new release, type a new tag such as `v1.1.0`, and publish. The ZIPs show up on the release a minute or so later.
- From a clone: push the tag, and the workflow creates the release for you.

  ```bash
  git tag v1.1.0
  ```

  ```bash
  git push origin v1.1.0
  ```

## Contributing

- Keep personal data out. No real person's data goes in templates, examples or tests.
- Make up every example, and label it as an illustration.
- Changes to `skill/reference/hard-rules.md` need a good reason. Those rules are what keeps every application honest and safe.

## Status

This is version 1. It's based on the system I use for my own job search, but this version hasn't been tested against real job sites yet. Known limits:

- I built and tested it in English. You can pick another language in setup, but the list of AI tells it avoids is English only.
- The Notion adapter is written but hasn't been run from start to finish in a real Notion workspace yet.
- Claude's scheduling and browser features change a lot. During setup, Job Hunter checks what your session can actually do and tells you what it found.

## License

[MIT](LICENSE)
