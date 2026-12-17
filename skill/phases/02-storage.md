# Phase 2: Storage

## 1. Choose the storage

Ask: "Where should your job application workspace live: Notion or Obsidian?"

- Notion: needs the Notion connector. Works even when the computer is off, which matters only for mail cleanup.
- Obsidian: a folder of plain Markdown files on this computer. No plugin needed.

If the user picks Notion and no Notion connector is available, say which connection is needed (the Notion connector, in Claude's connector settings) and offer Obsidian instead.

For Obsidian, ask the user to connect their vault folder, or a new subfolder inside it. Never ask for the home folder or a whole drive.

Now read the matching adapter file (`reference/adapter-obsidian.md` or `reference/adapter-notion.md`). Use only that adapter from here on.

## 2. Verify with a write and read test

Write a small test page ("Storage test" with today's date and a random word), read it back, compare, then remove it or leave it empty as the adapter describes. If the read does not match the write, stop and tell the user what failed. Do not go on with unverified storage.

## 3. Document archive

Tailored PDFs need a home.

- If a Google Drive connector is available, test it by creating a folder named "Job applications" and offer it as the archive.
- Otherwise, ask the user to pick a local folder. For Obsidian the default is inside the vault, beside each application note, and no extra folder is needed.

Note for Notion users: files may not be uploadable into a Notion files property from a Claude session. The adapter tells you to test this once. If it fails, the Documents field holds links to the archive instead.

## 4. Create the workspace

Using the adapter:

1. Create the parent "Job applications".
2. Create the seven pages from `templates/`: Daily application playbook, Job sites, Tailoring rules, Application Q&A bank, Experiences, the voice page (titled later, in phase 10; create it as "Voice" for now), and Setup state. Fill placeholders you already know. Leave the rest as `to fill in`.
3. Create a change log for every page except Setup state, from `templates/changelog.md`.
4. Create Applications with every field in the schema below. For Obsidian, also create the table view and a `Base documents` folder.
5. Copy `reference/hard-rules.md` into the playbook's Limits section, word for word. Drop its top heading and lower its other headings one level so they sit under Limits.
6. In the playbook's Settings, copy the browser choice from Setup state, set "If my browser is not reachable" to "Stop and report" (phase 5 asks about it), and set "Dry runs still required" to 1, "Schedule state" to "Not scheduled yet" and "Last completed run" to "none".

Every page opens with the same two notes, already in the templates: each run reads this page fresh before using it, and the user's edits win.

## Applications schema

Both adapters use exactly these field names. In Obsidian they are the front matter keys.

| Field | Type | Notes |
| --- | --- | --- |
| Company | Title | |
| Role | Text | The job title exactly as the posting words it. |
| Position | Select | Closest of the user's target titles. Options are generated in phase 4. |
| Status | Select | Found, Ready to Apply, Held at Submit, Applied, Screening, Interviewing, Offer, Rejected, Withdrew, Skipped, Archived. |
| Application date | Date | Set when the confirmation page is seen. |
| Posted | Date | When the posting went up, if shown. |
| First response | Date | |
| Next action date | Date | |
| Job description | URL | The company's own posting address. |
| Location | Text | As posted. |
| Work setup | Select | Remote, Hybrid, On-site. |
| Salary range | Text | Posted pay as written. Blank if none. |
| Salary given | Number | The figure entered on the form. |
| Applied via | Select | Greenhouse, Ashby, Lever, Workable, Workday, LinkedIn Easy Apply, Rippling, SmartRecruiters, Recruiter, Other. |
| Resume version | Text | For example "3.0 tailored for Company Role". |
| Documents | Files or links | Tailored resume first, then cover letter. |
| Contacts | Text | People at the company. |
| Comments | Text | Where it was found, one line on fit, gaps against the posting, anything odd about the form. |

Each application's body has two sections, described in `templates/application-note.md`: the job description snapshot and the application questions and answers.

## 5. Write

- Setup state: storage choice, workspace location, archive location, Notion file-upload test result if any, phases 0 to 2 done.
- Playbook Settings: the phase 1 answers (target, time, time zone, days), storage and archive.
- Show the user where the workspace is and how to open it.
