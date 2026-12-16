# Confirm Enrichment

> **Module:** `ssi_school_enrichment_enrichment`\
> **Model:** `school_enrichment`\
> **Menu:** School > Classroom > Enrichment & Enrichment > Enrichment\
> **Actor:** user in group `User` (School Enrichment)\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, and the **Challenge** in the **Enrichment** tab is
  filled in. Confirming an enrichment without a challenge is refused.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Access:** User is in group `User` (School Enrichment) and in a data ownership group
  such as `All` (School Enrichment) to see records of other users.

## Flow

1. Open the **School > Classroom > Enrichment & Enrichment > Enrichment** menu.
2. Open the enrichment to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**, shown on the statusbar.
- Approval records are created for each approver level defined by the approval template.
