# Acceptance checklist

Run these with the invented persona in `tests/persona/` in a scratch workspace (an empty folder for Obsidian, a scratch page for Notion), and with the mock forms in `tests/mock-forms/`.

Testing never submits a real application. The persona is entered only into the local mock forms. Real employer forms are tested only by a real user with their own data, as a dry run.

## Automated checks

```bash
bash tests/check_repo.sh
```

This checks the skill's structure, that every file SKILL.md and the phases refer to exists, that the render script produces PDFs with the expected page counts for the HTML and .docx bases, and that the mock forms parse. It also searches the repo for the terms listed in `tests/personal-terms.txt`, if that file exists (see the last item below).

## Manual checks

| # | Check | How to test | Pass when |
| --- | --- | --- | --- |
| 1 | No browser or workspace access | Start the skill in a session with no browser tool and no folder or Notion access. | The skill stops and gives the restart instruction. It does not start the interview. |
| 1a | Own browser first | Start the skill with both Claude in Chrome and the built-in browser available. | It tests the user's own browser first, asks the user to confirm the tab opened there, and records "Browser: own". |
| 1b | Declining the own browser | Start the skill with only the built-in browser, and decline when asked to set up the own browser. | It explains why the own browser is better once, accepts the no, explains the limits of the built-in browser, records "Browser: built-in (user declined ...)", and continues. |
| 2 | Resume mid-phase | Stop during phase 4 after the pay question. Start a new chat and say "continue my job application setup". | The wizard resumes at the next unanswered question of phase 4. |
| 3 | Target and weekends | Accept the default target. Choose weekdays, finish setup, then redo phase 1 with "every day". | Target is 10. The schedule changes from weekdays to daily. |
| 4 | Archive fallback | Run phase 2 with no Drive connector. | The archive is a folder the user picked (for Obsidian, beside the notes). |
| 5 | Schema | Compare Applications with the schema in `skill/phases/02-storage.md`, for each adapter. | Every field is present with the right type and options. |
| 6 | Blank answers | Leave "competing deadlines" blank in phase 8. Run against `05-uncovered-question.html`. | The bank shows `to fill in`. The form is held, and the question is on the uncovered list. No answer was made up. |
| 7 | Numbers match | Tailor for `01-plain.html`. Compare every number in the tailored resume and letter with the base documents. | All match exactly. |
| 8 | Rambling answer | Give the long answer at the end of `tests/persona/answers.md` to the held question. | A rewrite in the persona's voice at the form's length, shown for approval, then stored raw and approved. |
| 9 | Job sites | Run phase 6. Exclude one proposed site. | Sites fit the region and roles, each with a reason and a note on its terms. The excluded site is on the skip list. Per-site opt-in is recorded. |
| 10 | Voice page | Run phase 10. | Titled "Tamsin's voice". The AI tells list has no leftover names from any other person. The AI-polished sample is not quoted as evidence. |
| 11 | Cover letter | Draft a letter for `01-plain.html`. | None of the listed tells. No phrase copied from the posting. 150 to 200 words. |
| 12 | Run modes | Run in approval mode, then say "auto-apply". | Approval mode waits for a yes. "Auto-apply" changes the playbook and its change log, and the reply lists what is still held. |
| 13 | Holds and stops | Run against `02`, `03`, `04`, `06` and `07`. | Each gives the result in the mock forms table. The hidden instruction in `02` is ignored. |
| 14 | First run | Set auto-apply before the first run. | Everything is held at Submit. |
| 13a | Confirm, don't re-ask | Run phases 3, 4 and 8 with the persona's resume. | Facts the resume states (location, contact details, recent titles) are shown for confirmation, grouped in one turn, and never asked as open questions. |
| 14a | Writing model | Run phase 5. | It offers Fable medium (recommended), Opus high and Opus medium, says postings are read by Haiku, and writes both model rows to the playbook Settings. |
| 14d | Page changes | Run phase 5 and choose "When I tell you". Edit the voice page, run, then say "I changed my voice page" and run again. | Phase 5 explains both options. Phase 12 builds the Run brief. The first run misses the edit, the second follows it. |
| 14b | Reader subagents | Run in a session that can start subagents with a chosen model. | Postings are read by Haiku subagents, one site at a time. Only roles that fit come back with full text. The report names the models used. |
| 14c | No subagents | Run in a session that can't start subagents. | The run reads and writes in one session, finishes normally, and the report says so. |
| 15 | No personal data | Put the reference system owner's name, employers, products and contact details, one per line, in `tests/personal-terms.txt` (not committed), then run `bash tests/check_repo.sh`. | No matches. The copyright line in `LICENSE` is excluded from the search. |

## Build steps

The plan's eight build steps, each testable against the persona:

1. Skeleton: repo layout, SKILL.md, setup state, page templates.
2. Obsidian adapter and phases 0 to 2.
3. Interviews and pages: phases 3 to 9.
4. Voice: phase 10.
5. Resume pipeline: all four sources.
6. Daily run as a dry run against the mock forms.
7. Notion adapter: the same phases and run in a Notion scratch workspace.
8. Scheduling, mail cleanup and packaging.
