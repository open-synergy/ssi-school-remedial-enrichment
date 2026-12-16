# Approve Remedial and Enrichment Session

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** approver of the approval level\
> **State:** `confirm` → `done`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` grants `approve_ok` for state `confirm`; the
  actor is an active approver of the document.
- **Access:** User is the active approver.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Open the session to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Done**, shown on the statusbar, when every approval level is
  fulfilled.
- A document number is assigned.
