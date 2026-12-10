# Phase 1: Basics

Three questions, asked together in one turn.

## 1. Daily target

"How many submitted applications should I aim for per day? The default is 10."

Say this with the question: each application means reading a posting, tailoring two documents and filling a form in the browser, so ten a day uses a large share of a paid plan's usage allowance. A smaller number is a fine choice, and it can be changed later on the playbook page.

Store the number. If the user gives no number, store 10.

## 2. Run time and time zone

"What time should the daily run start, and in which time zone?"

Remind them: the run only starts if this computer is on and awake and the Claude desktop app is open at that time. If the computer was asleep, the app catches up with one run when it wakes, so a morning run may happen in the evening. Suggest a time when the computer is normally open and they are not using the browser heavily.

Store the time and the IANA time zone (for example `America/Denver`). If the user names a city, convert it and confirm.

## 3. Weekends

"Should I run on weekends too, or weekdays only?"

Store `Weekdays` or `Every day`. This decides the schedule preset in phase 12.

## Write

Hold these three answers until phase 2 has created the workspace, then write them to the playbook's Settings section and to Setup state. If the workspace already exists (the phase is being redone), write now and log the change. If the schedule exists and the time or the days changed, update the scheduled task as described in `reference/scheduled-task-prompts.md`.
