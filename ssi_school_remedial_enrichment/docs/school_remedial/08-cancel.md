# Cancel Remedial

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial`\
> **Menu:** School > Classroom > Remedial & Enrichment > Remedial\
> **Actor:** user in group `Validator` (School Remedial)\
> **State:** `draft` | `confirm` | `reject` | `done` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval**, **Rejected** or **Done**.
- **Config:** An active `policy.template` for this model grants `cancel_ok` for that
  state` to the actor's group.
- **Data:** A **Cancellation Reason** that can be used for this model exists.
- **Access:** User is in group `Validator` (School Remedial).

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Remedial** menu.
2. Open the remedial to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Cancellation Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**, shown on the statusbar.
- A new remedial for the same student, subject and term can be made.
- When the remedial was **Done**, its **Final Score** and **Result** are computed again
  by the final score rule of the company at that time; restarting the cancelled remedial
  computes them again by the rule that applies then.
