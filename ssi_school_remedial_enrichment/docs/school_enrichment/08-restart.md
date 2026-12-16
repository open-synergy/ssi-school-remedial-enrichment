# Restart Enrichment

> **Module:** `ssi_school_enrichment_enrichment`\
> **Model:** `school_enrichment`\
> **Menu:** School > Classroom > Enrichment & Enrichment > Enrichment\
> **Actor:** user in group `Validator` (School Enrichment)\
> **State:** `cancel` | `reject` → `draft`\
> **Requires:** `07-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled** or **Rejected**.
- **Config:** An active `policy.template` for this model grants `restart_ok` for that
  state` to the actor's group.
- **Access:** User is in group `Validator` (School Enrichment).

## Flow

1. Open the **School > Classroom > Enrichment & Enrichment > Enrichment** menu.
2. Open the enrichment to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft**, and the enrichment can be changed again.
- Restarting is rejected with an error when the student already has another active
  enrichment for the same subject in the same academic term.
