# Confirm Remedial and Enrichment Session

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** user in group `User` (School Remedial & Enrichment Session)\
> **State:** `draft` → `confirm`\
> **Requires:** `03-record-attendance`

## Pre-Condition

- **Record:** Status is **Draft** and the session has at least one attendance line.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Access:** User is in group `User` (School Remedial & Enrichment Session) and in a
  data ownership group such as `All` (School Remedial & Enrichment Session) to see
  records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Open the session to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**, shown on the statusbar.
- Approval records are created for each approver level defined by the approval template.
- Confirming is rejected when the session has no attendance line.
