# Phase 12: Dry run and schedule

## Before starting

Check Setup state for open items that block a run and settle them first:

- A PDF converter (preflight test 3), or a Google Doc base with Drive export.
- Pay floor and work authorization.
- A PDF-only resume: render the rebuilt template now, show the original and the rebuilt PDF side by side, and get the user's confirmation or a corrected file.
- At least one job site the user opted in to.

## 1. Run brief (only if "Check pages for changes" is "When I tell you")

Build the Run brief page from `templates/run-brief.md`, next to the playbook, and tell the user where it is. The dry run uses it, so any gap shows up now.

## 2. Dry run

Read the Daily application playbook in the workspace and follow it for one day, with this override: fill every form and hold every one at Submit, whatever the run mode says. Nothing is submitted. In Approval mode, still present the Found list and wait for the user's yes before filling forms, so they see the real flow.

A smaller target is fine for the dry run. Three roles is enough to exercise the system. Say that you are doing this.

End with the normal report, plus:

- Where each tailored resume and letter was saved, so the user can read them.
- Each open tab and what it shows.
- Every question the forms asked that the Q&A bank could not answer.

## 3. Review

Ask the user to look at the documents and the held forms. Collect corrections:

- A wording change in a letter or answer goes through the voice page's learning loop.
- A wrong or missing form answer goes into the Q&A bank.
- A fit miss ("I would not apply to this one") becomes a fit rule on the playbook.

The user may submit any held form themselves. If they do, set its Status to Applied with today's date. Otherwise leave it as Held at Submit, or set it to Skipped if they say so.

Ask whether they want another dry run. Go on only when they say the output is good. Then lower "Dry runs still required" on the playbook to 0 and log it.

## 4. Create the scheduled tasks

Follow `reference/scheduled-task-prompts.md`:

- The daily application run, at the user's time, on the days they chose.
- Mail cleanup, if they turned it on in phase 11.

After creating each task, tell the user:

- Its name, schedule and where to find it.
- Its approval (permission) setting, what that means for unattended runs, and how to change it.
- That the computer must be on and awake and the app open at run time, and that a missed run is caught up once when the computer wakes.

## 5. Finish

- Setup state: all phases done, with the date.
- Playbook Settings: schedule details, and Schedule state set to Active. Change log.
- Remind the user of the commands: "auto-apply", "approval mode", "pause", "resume", "dry run", "status", "redo <phase>", and, if runs read the Run brief, "I changed <page>".
- Remind them that every page is theirs to edit, and that runs follow the pages.
