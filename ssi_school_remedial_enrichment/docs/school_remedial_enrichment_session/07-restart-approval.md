# Restart Remedial and Enrichment Session Approval Process

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** user in group `Validator` (School Remedial & Enrichment Session)\
> **State:** `confirm` (unchanged)\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Record:** The approval of the session is stuck: no approver can act on it.
- **Config:** An active `policy.template` for this model grants `restart_approval_ok`
  for state `confirm` to the actor's group.
- **Access:** User is in group `Validator` (School Remedial & Enrichment Session).

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Open the session whose approval process needs restarting.
3. Click the **Restart Approval Process** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status stays **Waiting for Approval**.
- The existing approval records are discarded and new ones are created from the approval
  template, starting again from the first approver level.
