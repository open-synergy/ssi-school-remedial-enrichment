# Confirm Remedial

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial`\
> **Menu:** School > Classroom > Remedial & Enrichment > Remedial\
> **Actor:** user in group `User` (School Remedial)\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Access:** User is in group `User` (School Remedial) and in a data ownership group
  such as `All` (School Remedial) to see records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Remedial** menu.
2. Open the remedial to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**, shown on the statusbar.
- Approval records are created for each approver level defined by the approval template.
