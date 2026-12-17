# Phase 8: Q&A interview

Goal: fill the Application Q&A bank so that most forms can be completed without stopping. Use `interviews/application-questions.md` as the script, and `reference/regions.md` for which questions the user's region asks.

This is the longest phase. Say so, and pause whenever the user wants. Record the exact open question in Setup state when pausing.

## Order

1. **Contact, links and identity.** Already seeded from the profile. Confirm what you found in one turn (for example: "Your resume lists sam@example.com and 555-0142. Should I use those on forms?"), and ask only for what's missing.
2. **Logistics and eligibility.** Location, work setup, relocation, travel, work authorization, pay, start date, notice period, education, languages, referrals. Much of this came from phase 4. Ask only what is still blank.
3. **Yes or no screening defaults.** For example: 18 or over, willing to take an assessment, previously worked at this company. Ask each one. Never assume a yes.
4. **Voluntary self-identification.** Region-aware. Explain that every answer defaults to "decline to answer" and stays that way unless they set it. Ask once whether they want to set any. Never guess, infer or suggest an answer. Never ask about government ID numbers, bank details, date of birth or criminal history. Those are never stored.
5. **Motivation and fit.** Why they are looking, about themselves, what they want next, additional information. These are tailored for each company, so collect the raw material and mark the `[Tailor: ...]` slots. For "why this company" the raw material is what the user looks for in an employer in general, in their words: what draws them to a company, a team or a product, with a real example if they have one. The run combines it with facts from the company's own site. If it stays blank, "why this company" questions are treated as uncovered.
6. **Role-family questions.** Generate the list from the user's target titles using the question script. Ask for stories.

## How to ask for stories

Prefer stories over statements. For each one ask for context, the decisions they made, and facts and figures. Useful prompts:

- "What was going on before you got involved?"
- "What did you decide, and what did you rule out?"
- "What changed, and how do you know? Any numbers?"
- "Who else was involved, and what was your part?"

Let them answer at any length and in any form. Do not tidy the raw telling.

## What to store for each story

Three things:

1. **Raw.** The user's telling, as they gave it, with the date.
2. **Short version.** About 50 to 80 words, for small text boxes.
3. **Long version.** About 150 to 250 words.

Never pad. If the raw telling cannot support a length without adding facts, write it shorter, or ask for more and leave the long version as `to fill in`.

Draft the short and long versions only from the raw telling and the user's records. If the voice page exists, write them in that voice. If not (first pass through setup), write them plainly and mark them "recheck after voice setup". Phase 10 revisits them. Show both versions for approval. Only approved versions are used on forms. Where a needed detail is missing, put a `[bracketed placeholder]` and ask. A version with an open placeholder is not usable.

## Blank answers

If the user skips a question, store it as `to fill in`. At run time a required question with no answer causes a hold, never a made-up answer.

## Write

- Application Q&A bank, by section, with variants and `[Tailor: ...]` slots.
- Experiences: note any project that came up, for phase 9.
- Change log, Setup state.
