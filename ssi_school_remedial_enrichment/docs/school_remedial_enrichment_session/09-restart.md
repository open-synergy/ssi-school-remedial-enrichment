# Restart Remedial and Enrichment Session

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** user in group `Validator` (School Remedial & Enrichment Session)\
> **State:** `cancel` | `reject` → `draft`\
> **Requires:** `08-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled** or **Rejected**.
- **Config:** An active `policy.template` for this model grants `restart_ok` for that
  state to the actor's group.
- **Access:** User is in group `Validator` (School Remedial & Enrichment Session).

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Open the session to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft**, and the session can be changed again.
