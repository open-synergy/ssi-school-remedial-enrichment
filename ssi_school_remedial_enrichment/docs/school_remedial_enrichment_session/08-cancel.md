# Cancel Remedial and Enrichment Session

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** user in group `Validator` (School Remedial & Enrichment Session)\
> **State:** `draft` | `confirm` | `reject` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval** or **Rejected**.
- **Config:** An active `policy.template` for this model grants `cancel_ok` for that
  state to the actor's group.
- **Data:** A **Cancellation Reason** that can be used for this model exists.
- **Access:** User is in group `Validator` (School Remedial & Enrichment Session).

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Open the session to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Cancellation Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**, shown on the statusbar.
