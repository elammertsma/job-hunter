# Phase 0: Preflight

Goal: confirm you can do the work from this session, then find where to resume. Check capability, not location. A session may run in the cloud and still reach the user's computer through the Claude desktop app, so never decide from where you think you are running. Test.

## Test 1: the browser

The run works best in the user's own browser on their computer, where they are already signed in to their job sites. Try that first. The browser built into the Claude desktop app is the fallback. It starts with no sign-ins, so it is not a pass on its own while the user's browser is still untried.

If a workspace already exists, read its Setup state first (see "Find the resume point"). If a browser choice is recorded there, test that browser only and skip to "If the browser test or the workspace test fails" when it does not work. Offer the choice again only if the user asks, or says "use my browser" or "use the built-in browser".

### Step 1: try the user's own browser

Look for a tool that drives the user's real browser with their own profile and sign-ins. Today that is Claude in Chrome (its tools are usually named `claude-in-chrome`, and may need enabling first). Tool names change, so go by what the tool says it does.

If one is available but not connected yet (for example the extension is not installed), treat it as not available and go to Step 2. If one is available and connected, open a new tab to a neutral page (for example `https://example.com`), read the title back, then ask the user to confirm that the tab opened in the browser they normally use. Do not open job sites or read their signed-in pages as a test. Passing means a page opened and the user confirmed it was their browser. Having a tool listed is not a pass.

If it passes, record "Browser: own (Claude in Chrome)" in Setup state with the date, and go to Test 2.

### Step 2: if the user's browser is not available, explain why it matters

Say this once, in plain words, before falling back:

- In their own browser the run uses the job site accounts they already have. Many boards only show full listings, or only let you apply, when you are signed in, and some applicant tracking systems keep an account per employer.
- Their own browser looks like them to job sites, so it tends to meet fewer bot checks than a fresh browser.
- Held applications wait as open tabs in the browser they use every day, ready for them to finish.
- Claude never types their passwords either way. Their own browser simply already has the sign-ins.

Then tell them how to set it up, and check the current steps at support.claude.com before giving them, since the product changes. Today that means installing the Claude in Chrome extension in Chrome on this computer, signing in to it with the same Claude account, and allowing the desktop app to use it. Offer to wait and retest when they say it is done.

### Step 3: the user may decline

The user can say no, or not now. Do not push a second time in this phase. Fall back to the browser built into the Claude desktop app:

1. Open a tab to a neutral page and read the title back. If this fails too, go to "If the browser test or the workspace test fails".
2. Explain what changes, so they can decide with the facts:
   - Sites that need a sign-in to search or to apply are found-only or skipped, unless the user signs in to them in the built-in browser themselves. They can do that at any time, and the built-in browser keeps the sign-in. Claude never types the password for them.
   - More sites may show bot checks, and some boards may not load at all.
   - Fewer roles may be found, and the daily target may be missed more often. The report says when that happens.
3. Record "Browser: built-in (user declined their own browser on <date>)" in Setup state, and the same choice on the playbook's Settings.

The user can switch later by saying "use my browser". Then rerun this test, update Setup state, the playbook and the Job sites page, and log the change.

## Test 2: the workspace can be read and written

- If a workspace already exists (see "Find the resume point"), read its Setup state page and write today's date into its `Last preflight` line.
- If none exists yet, this test runs in phase 2 once the user has chosen storage. For now, check that at least one storage route is available: a Notion connector, or the ability to read and write files in a folder on the user's computer.

## If the browser test or the workspace test fails

Stop. Do not start interviewing, and do not offer a reduced version. A browser test fails only when neither the user's own browser nor the built-in browser can open a page. Tell the user, in these words or close to them:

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

- What the finished system does: finds matching roles each day, tailors the resume and cover letter from facts they supplied, fills forms in a browser on their computer (ideally their own, where they are signed in to their job sites), tracks every application, and reports once per run.
- What it will never do: invent facts, type passwords, create accounts, solve captchas, or tick consent boxes without their yes.
- Setup is thirteen short phases and takes more than one sitting. They can stop at any point and resume by saying "continue my job application setup".
- What they need to hand: their resume (an editable file is best), optionally one or two cover letters, and a few things they wrote themselves.
- Runs need this computer on and the Claude desktop app open.
