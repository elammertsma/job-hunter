# Phase 0: Preflight

Goal: confirm you can do the work from this session, then find where to resume. Check capability, not location. A session may run in the cloud and still reach the user's computer through the Claude desktop app, so never decide from where you think you are running. Test.

## Test 1: a browser tab can be opened

Open a tab to a neutral page (for example `https://example.com`) with whichever browser tool this session has: the browser built into the Claude desktop app, or the user's Chrome through Claude in Chrome. Read the page title back. If the browser tools need enabling, enable them. Passing means you opened a page and read it. Having a tool listed is not a pass.

## Test 2: the workspace can be read and written

- If a workspace already exists (see "Find the resume point"), read its Setup state page and write today's date into its `Last preflight` line.
- If none exists yet, this test runs in phase 2 once the user has chosen storage. For now, check that at least one storage route is available: a Notion connector, or the ability to read and write files in a folder on the user's computer.

## If either test fails

Stop. Do not start interviewing, and do not offer a reduced version. Tell the user, in these words or close to them:

> I can't reach a browser or your workspace from this chat. Please open the Claude desktop app on the computer that is signed in to your job sites, start a chat there, and run this skill again. Your progress is saved.

Say which test failed and what you tried. If Notion is the storage and only the browser failed, say that the pages are fine and only form filling is blocked.

## Test 3: a PDF converter (does not block setup)

Run `python3 scripts/render_pdf.py --check` (from the skill folder, on the user's computer). It reports which converters are present for HTML and for .docx. If something is missing, name exactly what and how to get it (Chrome, Edge or Chromium for HTML; LibreOffice or Microsoft Word for .docx). Record the result in Setup state. A missing converter blocks phase 12, not the interviews. If the script cannot run at all (no Python), record that, and in phase 3 steer the user toward a Google Doc resume, which the Drive connector can export to PDF.

## Find the resume point

1. Look for an existing workspace: a Notion page named "Job applications" that contains a "Setup state" sub-page, or a connected folder that contains `Job applications/Setup state.md`. If the user has more than one candidate, ask which.
2. If found, read Setup state. It holds the storage choice, the completed phases, the current phase and its open question. Resume there and tell the user: what is done, where you are picking up, what is left.
3. If not found, this is a new setup. Give the short introduction below and go to phase 1. Answers from phase 1 are held in the conversation and written to Setup state as the first act of phase 2.

## Introduction for a new setup

Say, briefly:

- What the finished system does: finds matching roles each day, tailors the resume and cover letter from facts they supplied, fills forms in their own signed-in browser, tracks every application, and reports once per run.
- What it will never do: invent facts, type passwords, create accounts, solve captchas, or tick consent boxes without their yes.
- Setup is thirteen short phases and takes more than one sitting. They can stop at any point and resume by saying "continue my job application setup".
- What they need to hand: their resume (an editable file is best), optionally one or two cover letters, and a few things they wrote themselves.
- Runs need this computer on and the Claude desktop app open.
