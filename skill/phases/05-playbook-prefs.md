# Phase 5: Playbook preferences

Ask these as choices, two or three per turn. State the default each time.

1. **Run mode.** Approval (default): each run presents the day's roles and waits for a yes before applying. Auto-apply: runs apply without asking. Explain what auto-apply still will not do: type passwords, create accounts, solve captchas, or tick consent, terms or attestation boxes without their yes. Those become holds. The first run is always a dry run in either mode.
2. **Easy-apply flows** (for example LinkedIn Easy Apply). Use them, or always go to the company's own form? Default: company's own form when one exists.
3. **Sites that need an account.** Default: skip and list them. The user may allow named sites where they already have an account and are signed in, in the browser recorded in Setup state. You never create accounts or type passwords.
4. **When their own browser is not reachable at run time** (only if they chose their own browser). Default: stop and report. Or: run in the built-in browser with whatever sign-ins it has, and say so in the report.
5. **Consent boxes.** Default and minimum: every consent, terms, privacy, background check or attestation box needs their yes for that form, so the form is held at Submit. Ask whether there are kinds of box they want raised first in the report. They cannot pre-approve boxes in general. Say why: these are legal statements made in their name.
6. **Dedupe window.** Default 3 months: the same job at the same company is skipped if applied to within the window.
7. **Cover letters.** When a form makes the letter optional: always attach one (default), or only when required?
8. **Writing model.** Ask which model tailors the resumes and cover letters and drafts tailored answers. Offer these, in this order:
   1. Fable, medium effort (recommended)
   2. Opus, high effort
   3. Opus, medium effort

   Say this with the question: job postings are already read quickly, accurately and cheaply by the Haiku model, so this choice only covers the writing. Fable is recommended for the best understanding of their records and the best tailoring. Also say that where the app doesn't let the skill choose models, runs use whatever model the session or scheduled task runs on, and the report says which model wrote the documents. See `reference/models.md`.
9. **Checking pages for changes.** Ask how runs should pick up edits the user makes to the playbook, job sites, tailoring rules and voice pages:
   1. Check every run (default, recommended): each run reads those pages in full. Less effort for the user, since any edit counts from the next run, but each run costs slightly more.
   2. When I tell you: setup builds a shorter Run brief from those pages, and runs read that instead. A bit cheaper per run, but edits to, for example, the writing rules or the playbook won't count until the user tells Claude they changed something ("I changed my tailoring rules").

   The Q&A bank, Experiences and the hard rules are read in full either way.
10. **Report.** Where the end-of-run report goes: this chat (default), and whether they also want it written to a page.

Then ask the open question, in these words: "Is there any preference I have not asked about?" Turn each answer into a plain rule on the playbook.

## Write

- Playbook: Run mode, Policies and Settings sections, including "Reading job postings" (Haiku, high effort) and "Tailoring and writing" (their choice), and "Check pages for changes".
- Job sites page: the list of sites the user allowed that need an account (phase 6 completes it).
- Change log entries, Setup state.
