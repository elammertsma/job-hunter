# Daily application playbook

> Each run reads this page fresh before using it.
> Your edits win. If you change a rule here, the next run follows it.

This page is the source of truth for the daily run. Rules are written as plain rules. Changes are recorded in this page's change log.

## Settings

| Setting | Value |
| --- | --- |
| Daily target (submitted applications) | {daily_target} |
| Run time and time zone | {run_time} {time_zone} |
| Run days | {run_days} |
| Schedule state | {not_scheduled_yet_active_or_paused} |
| Last completed run | {date_or_none} |
| Browser | {own_browser_or_builtin} |
| If my browser is not reachable | {stop_and_report_or_use_builtin} |
| Reading job postings | {reader_model} |
| Tailoring and writing | {writer_model} |
| Check pages for changes | {every_run_or_when_told} |
| Storage | {storage} at {workspace_location} |
| Document archive | {archive_location} |
| Region | {region} |
| Language and spelling | {language}, {spelling_variant} |
| Dedupe window | {dedupe_window} |
| Mail cleanup | {mail_cleanup} |
| Report goes to | {report_destination} |
| Live numbers | {live_numbers} |
| Dry runs still required | {dry_runs_remaining} |

## Run mode

Mode: **{run_mode}**

- **Approval.** After Step 1 the run records each role as Found and presents the list, with one line on fit for each. It waits. The user approves all, some or none, and Step 2 runs for the approved roles. Roles not approved are set to Skipped with the reason "not approved".
- **Auto-apply.** The run goes straight from Step 1 to Step 2. Everything under Holds and stops still applies.
- **Dry run.** While "Dry runs still required" is above 0, or when the user asks for a dry run, every form is filled and held at Submit, whatever the mode. In Approval mode a dry run still presents the Found list and waits for a yes before filling forms. The count is set to 1 at setup and is lowered by one when the user has reviewed a dry run and accepted its output.

## Fit criteria

### Target titles

{target_titles_by_company_size}

### Location and work setup

{location_and_work_setup}

### Strong signals

{strong_signals}

### Negative signals

Skip always:

{skip_always}

Apply, but mention in the report:

{mention_but_apply}

### Pay

- Floor: {pay_floor} {currency} per {period}. When pay is posted and its top is below the floor, skip.
- Preferred figure for forms: {pay_preferred} {currency} per {period}.
- When no pay is posted: {no_pay_posted_rule}

### Travel, work authorization, exclusions

- Travel: {travel}
- Work authorization: {work_authorization}
- Industries and companies to skip: {exclusions}

## Policies

- Easy-apply flows: {easy_apply_policy}
- Sites that need an account: {account_sites_policy}
- Consent boxes: every consent, terms, privacy, background check or attestation box needs the user's yes for that form. Raise first in the report: {consent_priority}
- Cover letter when optional: {optional_letter_policy}
- Other preferences: {other_preferences}

## Before every run

1. If "Check pages for changes" is "Every run": read this page, then the Job sites page, and read the Tailoring rules, Q&A bank, Experiences and voice pages before first use in the run. If it is "When I tell you": the Run brief stands in for this page, the Job sites page, the Tailoring rules and the voice page. Read the Q&A bank and Experiences in full before first use either way.
2. Check that the browser in Settings can open a tab, and that the workspace can be read and written. If the user's own browser is set and cannot be reached, follow "If my browser is not reachable": stop and report (the default), or run in the built-in browser and say so in the report. If no browser can be reached, stop and report that the run needs the Claude desktop app open on the computer that is signed in to the job sites.
3. If "Last completed run" in Settings is today, do not run again. Report that and stop. If this run started late (a catch-up after the computer was asleep), run normally and say so in the report.
4. If the schedule state is Paused, stop and say so. "Not scheduled yet" does not stop a run the user asked for.
5. If live numbers are on, refresh each figure once, before the first application. Change only the numbers and their dates.
6. Review open items: applications with status Held at Submit or Found from earlier runs, and uncovered questions the user has since answered. Finish what can be finished. These count toward today's target.

## Step 1. Find the roles

Follow `reference/models.md`: where this session can start subagents with a chosen model, reader subagents on the "Reading job postings" model do items 1 to 5 and return their results, and this session checks them and does items 6 and 7. Otherwise this session does every item.

1. Search the sites in the order on the Job sites page. Use each site's own filters for location, pay, title and remote before reading results.
2. For each candidate, open the company's own posting and record its address. If the company's own site does not show a role the board lists as open, treat it as a red flag.
3. Dedupe by company and role title, wherever the role was found. Skip only the same job applied to within the dedupe window.
4. Read the full posting before listing a role. Check it against the fit criteria. Drop roles that exclude the user's location, and list them as skipped with the reason.
5. Open the application form and look it over before any tailoring. A sign-in wall, a red flag, or a required field for a government ID number, bank details, date of birth or criminal history means skip. A notice asking applicants not to use AI means hold with nothing entered or drafted. Check the required fields against the Q&A bank and note any question the bank cannot answer.
6. Every role skipped in this step gets an application record with status Skipped and the reason in Comments, so later runs do not find it again, and a line in the report.
7. Stop when the target is reached. Go below the target only when every site is exhausted, and say so in the report.

In Approval mode: create a record with status Found for each role, present the list and wait.

## Step 2. Apply, one role after another

For each role:

1. Create the application record (or update the Found record) with status Ready to Apply, and save the job description snapshot: the posting address, the date copied, then the full posting text word for word with its headings.
2. Tailor the resume and cover letter where the form takes them, following the Tailoring rules page, on the "Tailoring and writing" model (see `reference/models.md`). Run the voice page's drafting procedure on the letter and on every tailored answer. Archive the PDFs and attach them to the record.
3. Fill the form from the Q&A bank. Tailor only the slots marked `[Tailor: ...]`. Give pay as the preferred figure. For every voluntary self-identification question, choose the form's decline option where one exists and otherwise leave it empty, unless the bank holds the user's own answer. For "why this company" questions, draft from the user's raw material in the bank plus facts from the company's own site. If the raw material is `to fill in`, treat the question as uncovered.
4. Check for a hold or stop (below). If none applies and this is not a dry run: submit, check that the confirmation page appeared, set status to Applied with today's date, and append the questions and answers.
5. If held: set status to Held at Submit, append the questions and answers so far, and leave the tab open.
6. Rotate between sites, so several applications never go through one board in a row.
7. Close finished tabs. Leave held and stuck tabs open.

The questions and answers section lists each question word for word with the answer entered, the files uploaded and any boxes ticked. Contact fields and self-identification answers are left out. It is append only.

## Holds and stops

| Situation | What the run does |
| --- | --- |
| A consent, terms, privacy or attestation box | Fills everything else, holds at Submit, lists the box in the report. |
| A required question the bank cannot answer | Same hold. The question is added to the bank's uncovered list with the company and date. |
| A typed signature is required | Same hold. The user signs. |
| A captcha, picture check or emailed code | Fills everything else, leaves the check untouched and the tab open, sets Held at Submit, notes it in Comments, moves on. |
| An account or sign-in is required | Skips and lists it, unless this page allows that site and the browser in use is already signed in. In the built-in browser, also says the user can sign in to that site there themselves. |
| The employer asks applicants not to use AI | Enters nothing and drafts nothing. Sets Held at Submit with the reason, and tells the user, who decides whether to apply by hand. Never submits. |
| A red flag on the Job sites page | Skips and mentions it. |
| The form requires a government ID number, bank details, date of birth or criminal history | Skips and lists it. |
| Anything on the form is unclear or would need a guess about the user | Holds and asks. |

A hold is never worked around.

## Step 3. Report and clean-up

Send one report per run:

- **Submitted:** company, role, link to the record.
- **Skipped:** company, role, reason.
- **Held:** company, role, and exactly what the user must do in each open tab.
- **New questions:** each uncovered question, word for word, with the company.
- **Found:** how many matching roles were found against the target, and whether any site was exhausted.
- **Models:** how postings were read (reader subagents or this session) and which model wrote the documents, and whether that matches Settings.
- **Browser:** which browser the run used, and any site that did not load or needed a sign-in the browser did not have.
- Anything guessed or uncertain, in one line each.

Then write today's date to "Last completed run" in Settings (not after a run that stopped at the checks in "Before every run"), and log anything learned (a new red flag, a site that showed bot checks) to the right page's change log.

## Answering a missing question

The user may answer in any form and at any length. Then:

1. Rewrite the answer in the user's voice at the length the form allows, using only facts from the answer and the user's records.
2. Show the rewrite for approval.
3. Store the raw answer and the approved version in the Q&A bank, and remove the question from the uncovered list.
4. Finish the held form. If it also has a consent box or another hold, that hold still stands.

## Limits

These rules cannot be switched off. They are copied from the skill's hard rules at setup.

{hard_rules}
