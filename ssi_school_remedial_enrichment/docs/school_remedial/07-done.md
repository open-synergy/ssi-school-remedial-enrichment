# Finish Remedial

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial`\
> **Menu:** School > Classroom > Remedial & Enrichment > Remedial\
> **Actor:** user in group `User` (School Remedial)\
> **State:** `open` → `done`\
> **Requires:** `03-approve`

## Pre-Condition

- **Record:** Status is **On Progress**.
- **Record:** When the **Result** is **Not Passed**, the **Follow-up** tab has a note.
- **Config:** An active `policy.template` for this model grants `done_ok` for state
  `open` to the actor's group.
- **Access:** User is in group `User` (School Remedial) and in a data ownership group
  such as `All` (School Remedial) to see records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Remedial** menu.
2. Open the remedial to finish.
3. When the result is **Not Passed**, open the **Follow-up** tab and fill in the note.
4. Click the **Done** button.
5. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Done**, shown on the statusbar.
- The score of the report card line is not changed.
- The **Final Score** and the **Result** do not change any more, even when the final
  score rule of the company is changed later.
- Finishing is rejected with an error when the result is **Not Passed** and the
  follow-up note is empty.
