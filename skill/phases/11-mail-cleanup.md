# Phase 11: Mail cleanup

Optional. If no Gmail or Outlook connector is available, say that this step needs one, record "Mail cleanup: off (no mail connector)" and move on.

## Ask

"Do you want me to label and archive application mail every hour from 7 AM to 11 PM? I would file confirmations and rejections under a label, mark rejections in your Applications, and flag any reply that needs you. I never delete mail and never send any."

If yes, ask:

1. The label or folder name. Default: "Job applications".
2. Whether to keep the hours 7 AM to 11 PM local time.
3. Whether confirmations should be archived out of the inbox (default) or only labeled.

## Limits, stated to the user

- Labels and archives only. Nothing is deleted, sent, forwarded or unsubscribed.
- Replies from a person (a recruiter, a scheduling request, a question) are never archived. They are flagged and listed.
- A rejection sets the application's Status to Rejected and fills First response if it is empty. An interview invitation is flagged for the user and the status is left for them, since v1 covers applying only.

## Write

- Playbook Settings: mail cleanup on or off, provider, label, hours.
- The task itself is created in phase 12, after the dry run.
- Change log, Setup state.
