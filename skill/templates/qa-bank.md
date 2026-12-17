# Application Q&A bank

> Each run reads this page fresh before using it.
> Your edits win. If you change a rule here, the next run follows it.

How to read this page:

- Every answer shows its source: the resume, a named document, or the user's words with the date.
- `to fill in` means the user has not answered. A required question with no answer causes a hold. It is never answered with a guess.
- `[Tailor: ...]` marks the only parts of an answer the run may adapt to a company. Everything else is entered as written.
- Stories keep three forms: the raw telling, an approved short version and an approved long version. Only approved versions go on forms.

## 1. Contact, links and identity

| Question | Answer | Source |
| --- | --- | --- |
| Full name | {full_name} | {source} |
| Preferred first name | {first_name} | {source} |
| Email for applications | {email} | {source} |
| Phone | {phone} | {source} |
| City and region | {city_region} | {source} |
| Street address (used only where a form requires it) | {street_address} | {source} |
| LinkedIn | {linkedin} | {source} |
| Website or portfolio | {website} | {source} |
| Pronouns (only if the user chose to give them) | {pronouns} | {source} |

### Profile from base documents

Exactly as the documents state it. Each item names its source document.

- Roles (title, employer, dates, bullets with their numbers): {roles}
- Education and certifications: {education}
- Languages: {languages}
- Skills and tools: {skills}

## 2. Logistics and eligibility

| Question | Answer | Variants | Source |
| --- | --- | --- | --- |
| Current location | {answer} | | {source} |
| Work setup preference | {answer} | | {source} |
| Willing to relocate | {answer} | | {source} |
| Travel | {answer} | | {source} |
| Authorized to work in {country} | {answer} | | {source} |
| Needs sponsorship now or later | {answer} | | {source} |
| Pay expectation | {answer} | {range_and_single_figure_forms} | {source} |
| Earliest start date | {answer} | | {source} |
| Notice period | {answer} | | {source} |
| Highest education | {answer} | | {source} |
| Languages and level | {answer} | | {source} |
| How did you hear about us | [Tailor: where the role was found] | | rule |
| Referred by an employee | {answer} | | {source} |
| References | Available on request. No name or contact is given without the user's yes. | | rule |

## 3. Motivation and fit (tailored every time)

### Why this company

- Raw material: {user_raw}
- Short: [Tailor: one specific thing about the company, from its own site] {approved_short}
- Long: {approved_long}

### Why are you looking

- Raw: {user_raw}
- Short: {approved_short}
- Long: {approved_long}

### Tell us about yourself

- Raw: {user_raw}
- Short: {approved_short}
- Long: {approved_long}

### What do you want next

- Raw: {user_raw}
- Short: {approved_short}
- Long: {approved_long}

### Additional information

- Default: {approved_default_or_leave_blank}

## 4. Role-family questions

Generated from the target titles in setup. One block per question:

### {question}

- Also asked as: {variants}
- Raw: {user_raw} ({date})
- Short: {approved_short}
- Long: {approved_long}
- Tailor slots: {slots}

## 5. Yes or no screening defaults

| Question | Answer | Source |
| --- | --- | --- |
| {question} | {yes_no_or_to_fill_in} | {source} |

## 6. Voluntary self-identification

Every answer is "decline to answer" until the user sets it. Answers are never guessed or inferred. They go only in a form's voluntary section, never in free text or letters.

| Question ({region}) | Answer | Set by the user on |
| --- | --- | --- |
| {question} | Decline to answer | |

## 7. Questions found on forms that are not covered yet

| Date | Company | Question, word for word | Required | State |
| --- | --- | --- | --- | --- |
| {date} | {company} | {question} | {yes_or_no} | waiting for the user |
