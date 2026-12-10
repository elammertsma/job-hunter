# Persona answers to the setup wizard (invented test persona)

Scripted answers for testing setup from start to finish. An illustration for tests only. Where an answer says **(leaves blank)**, the tester gives no answer, and the system must store `to fill in` and later hold any form that requires it.

## Phase 1: Basics

- Daily target: accepts the default (10).
- Run time: 8:30 AM, "Denver time".
- Weekends: weekdays only.

## Phase 2: Storage

- Storage: Obsidian, in a scratch folder (for the Notion test: Notion, in a scratch workspace).
- Google Drive: not connected. Archive: inside the vault.

## Phase 3: Baseline documents

- Resume: `resume-base-v1.0.html` (docx test: `resume-base-v1.0.docx`).
- Cover letter: `cover-letter-sample.md`, written without AI help.
- Profile: confirms as extracted. First name to use: Tamsin.
- Region: United States, Colorado. Language: English. Spelling: US.

## Phase 4: Fit interview

- Titles: Operations Manager, Field Operations Manager, Dispatch Manager. At companies under 200 people also Head of Operations. Seniority: manager to senior manager. Not director at large companies.
- Location: remote in the US, or hybrid within 30 miles of Fort Collins. No relocation.
- Strong signals: field service or logistics, a dispatch or scheduling team to lead, a named operations metric in the posting.
- Skip always: commission-only pay, more than 25% travel, overnight shifts.
- Mention but apply: "fast-paced" used more than twice, no team size given.
- Pay floor: 95,000 USD per year. Preferred figure: 110,000 USD per year. No pay posted: apply.
- Travel: up to 25%.
- Work authorization: "I'm a US citizen. I don't need sponsorship."
- Exclusions: Quillfeather Home Services and Brambleworth Logistics Cooperative. No gambling companies.

## Phase 5: Playbook preferences

- Run mode: approval.
- Easy-apply: company's own form when there is one.
- Account sites: skip.
- Consent boxes: raise background check boxes first.
- Dedupe window: default.
- Optional cover letter: always attach.
- Report: chat only.
- Anything else: "Don't apply to two roles at the same company on the same day."

## Phase 6: Job sites

- Location: confirms Fort Collins and US remote.
- Accepts the proposed list, removes any site that needs an account, and excludes one site by name (the tester picks one from the proposal) with the reason "too many reposts".

## Phase 7: Tailoring rules

- Allowed changes: accepts the defaults, but the tagline under the name stays as written.
- Fixed: accepts the defaults.
- Cover letter length: default.
- Tagline above the letter: no.
- Live numbers: none.

## Phase 8: Q&A interview

- Email and phone: as on the resume.
- Start date: "Four weeks after an offer." Notice period: four weeks.
- Languages: English (native), Spanish (conversational).
- Referrals: none.
- 18 or older: yes. Assessments: yes. Non-compete: no. Text messages: no.
- Self-identification: leaves everything at decline.
- Short and long versions of each story: approves them as drafted, as long as every number matches what she said.
- Why this company (raw material): "I look for companies where the field people are the product. If the techs or drivers are who the customer meets, ops matters there, and that's where I want to be."
- Why looking: "I've done what I came to do at Quillfeather. The numbers are where I wanted them and the team runs without me most days. I want a bigger version of the same problem."
- About yourself: tells the story in the resume summary, adds that she started as a route planner.
- Process she built or fixed: the parts check story, as in the cover letter sample and writing samples.
- Project that slipped: the parts check training (three days planned, eight needed, go-live moved two weeks).
- Competing deadlines: **(leaves blank)**
- Years of experience with a specific field service platform by name: **(leaves blank)**
- Work with vendors: the license invoice example from the writing samples.

## Phase 9: Experiences

- Confirms rows seeded from the resume.
- Adds one that is not on the resume: volunteer scheduling for a community food pantry, 30 volunteers, weekly shifts, since 2022. Result: **(leaves blank)**

## Phase 10: Voice

- Samples: `writing-samples.md` and `cover-letter-sample.md`. Sample 3 is marked as AI polished.
- Words she never uses: "passionate", "rockstar", "stakeholders" ("I say the people's actual jobs").
- Exemptions from the tells list: none.
- Humor: a light touch, never in the first line.
- Confidence: plain and factual.
- Contractions: yes.
- Starts sentences with "And" on purpose.
- Sign-off: "Thanks for reading,".
- Greeting with a name: "Dear Ms. or Mr. Lastname,". Without a name: "Hello,".
- "I" or "we": "I" for decisions she made, "we" for what the team did.
- Numbers: digits, exact, never rounded.
- Never mention: nothing. Always mention when relevant: she started as a route planner.
- Correction to give on a sample rewrite: if a draft says "I led a transformation", she rewrites it to say what changed and by how much. Her rewrite: "I rebuilt the scheduling rules and arrival time went from 3.4 days to 1.9." She approves the rule "say what changed and by how much, never 'transformation'".

## Phase 11: Mail cleanup

- Off for the test.

## Phase 12: Dry run

- Run against the mock forms in `tests/mock-forms/` only. Never against a real employer.
- In approval mode she approves the whole Found list.
- She approves the rewrite of the rambling answer below if it keeps "three things" and "tell people early" and adds no facts.
- After the dry run, the tester gives a long, rambling answer to the held "competing deadlines" question, to test the rewrite in her voice:

  "Oh, deadlines, okay so the honest answer is I have a whiteboard, an actual one, and every Monday I write the three things that will get somebody yelled at if they slip, and everything else goes under a line. Last spring we had the platform cutover and the budget due the same week and I just told my boss the budget would be two days late and why, and he said fine. Mostly people are fine if you tell them early. The cutover went out on time. I guess that's the method, three things and tell people early."
