# Restart Remedial

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial`\
> **Menu:** School > Classroom > Remedial & Enrichment > Remedial\
> **Actor:** user in group `Validator` (School Remedial)\
> **State:** `cancel` | `reject` → `draft`\
> **Requires:** `08-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled** or **Rejected**.
- **Config:** An active `policy.template` for this model grants `restart_ok` for that
  state` to the actor's group.
- **Access:** User is in group `Validator` (School Remedial).

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Remedial** menu.
2. Open the remedial to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft**, and the remedial can be changed again.
- Restarting is rejected with an error when the student already has another active
  remedial for the same subject in the same academic term.
