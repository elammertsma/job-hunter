# Scheduled tasks

Create these only at the end of phase 12, after the user has reviewed a dry run.

Product behavior changes. Before creating tasks, check what this session can actually do (which scheduling tool is available, and what it says about where tasks run), and tell the user what you found. The facts below were checked against Claude's documentation in December 2026.

## What the run needs

The daily run needs a browser on the user's computer. A task can be scheduled in the desktop app to run on the computer, or it may run in the cloud and reach the computer through the desktop app. Either way the browser, and an Obsidian folder, are reachable only while the Claude desktop app is open on that computer and the computer is awake. So:

- If the scheduling tool offers a choice, create the daily run as a task that runs on, or requires, the user's computer.
- A local task that is missed while the computer sleeps is caught up once when it wakes (the most recent missed run only). The playbook tells a late run what to do.
- The user can keep the computer from idle-sleeping with the desktop app's "Keep computer awake" setting. A closed laptop lid still sleeps.

## Task 1: Daily application run

- Name: `daily-application-run`
- Schedule: the user's run time. Run days "Weekdays" uses the weekday schedule. "Every day" uses the daily schedule.
- Needs the computer: yes.
- Prompt, with the bracket filled in:

```
Read the Daily application playbook in [workspace] and follow it. Send one report at the end.
```

Model: if the scheduling tool or the task page lets you choose the task's model and effort, set them to the playbook's "Tailoring and writing" setting, so the run writes on that model without a writer subagent. If you can't set it, tell the user where to set it on the task page. The run still works: reading goes to Haiku subagents where the session allows, and the report says which model wrote.

If "Check pages for changes" is "When I tell you", use this prompt instead:

```
Read the Run brief in [workspace] and follow it as the Daily application playbook. Send one report at the end.
```

`[workspace]` is the location from Setup state, for example the Notion page "Job applications" or the folder path of the vault's `Job applications` folder. Add nothing else to the prompt. Behavior belongs on the playbook page, where the user can edit it.

## Task 2: Mail cleanup (only if turned on)

- Name: `application-mail-cleanup`
- Schedule: hourly from 7 AM to 11 PM local time (cron `0 7-23 * * *`), or the hours the user chose.
- Needs the computer: Obsidian yes. Notion no.
- Prompt, with the brackets filled in:

```
Label and archive application confirmations and rejections under [label]. Mark rejections in Applications in [workspace]. Never delete mail. Flag any reply that needs the user.
```

## How to create them

1. If this session has a tool for creating scheduled tasks, use it, with the names, schedules and prompts above.
2. If it does not, give the user the steps for the desktop app: open the Scheduled tasks page, start a new task, turn on the option to run only on this computer, pick the workspace folder (for Notion, any small folder), paste the prompt, and choose the schedule. Then ask them to confirm it is created.

## Approval setting

Each scheduled task has its own permission (approval) setting. After creating each task:

1. Tell the user which setting the task got, in plain words: whether a run will stop and wait for them to approve actions, or proceed on its own.
2. Tell them how to change it: on the task's detail page, through Edit.
3. Suggest they click "Run now" once while watching, and answer permission prompts with "always allow" only for routine actions they are comfortable with, such as reading and navigating pages and editing their workspace. They can keep approving the rest by hand. A run that is waiting on a prompt does nothing until they answer it in that run's session.
4. Record the setting in Setup state.

This setting is separate from the playbook's run mode. Approval mode in the playbook means "ask me before applying to these roles". The task's permission setting controls whether tool actions need a click.

## Pause, resume and changes

- "Pause": set the tasks to Paused (ask the scheduling tool, or tell the user to toggle Status on the task page), and set Schedule state to Paused on the playbook. The playbook check is the backstop if the task could not be paused.
- "Resume": the reverse.
- A changed run time or run days: update the task's schedule, the playbook Settings, and log it.
