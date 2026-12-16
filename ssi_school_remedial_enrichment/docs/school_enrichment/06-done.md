# Finish Enrichment

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_enrichment`\
> **Menu:** School > Classroom > Remedial & Enrichment > Enrichment\
> **Actor:** user in group `User` (School Enrichment)\
> **State:** `open` → `done`\
> **Requires:** `03-approve`

## Pre-Condition

- **Record:** Status is **On Progress**.
- **Record:** The **Result Note** in the **Enrichment** tab is filled in, or is filled
  in during the flow.
- **Config:** An active `policy.template` for this model grants `done_ok` for state
  `open` to the actor's group.
- **Access:** User is in group `User` (School Enrichment) and in a data ownership group
  such as `All` (School Enrichment) to see records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Enrichment** menu.
2. Open the enrichment to finish.
3. Click **Edit**, open the **Enrichment** tab, fill in the **Result Note** when it is
   empty, then click **Save**.
4. Click the **Done** button.
5. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Done**, shown on the statusbar.
- The score of the report card line is not changed.
- Finishing is rejected with an error when the **Result Note** is empty.
