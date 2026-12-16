# Cancel Enrichment

> **Module:** `ssi_school_enrichment_enrichment`\
> **Model:** `school_enrichment`\
> **Menu:** School > Classroom > Enrichment & Enrichment > Enrichment\
> **Actor:** user in group `Validator` (School Enrichment)\
> **State:** `draft` | `confirm` | `reject` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval** or **Rejected**.
- **Config:** An active `policy.template` for this model grants `cancel_ok` for that
  state` to the actor's group.
- **Data:** A **Cancellation Reason** that can be used for this model exists.
- **Access:** User is in group `Validator` (School Enrichment).

## Flow

1. Open the **School > Classroom > Enrichment & Enrichment > Enrichment** menu.
2. Open the enrichment to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Cancellation Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**, shown on the statusbar.
- A new enrichment for the same student, subject and term can be made.
