# Record Remedial Attempt

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial`\
> **Menu:** School > Classroom > Remedial & Enrichment > Remedial\
> **Actor:** user in group `User` (School Remedial)\
> **State:** `open` (unchanged)`\ **Requires:** `03-approve`

## Pre-Condition

- **Record:** Status is **On Progress**.
- **Config:** **Maximum Attempts** in **Settings** is not reached by the remedial, or it
  is 0 (unlimited).
- **Access:** User is in group `User` (School Remedial) and in a data ownership group
  such as `All` (School Remedial) to see records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Remedial** menu.
2. Open the remedial to record an attempt for.
3. Click the **Edit** button.
4. Open the **Attempts** tab.
5. Click **Add a line**, and fill in the new row of the list:
   - **Date** _(required)_: Enter the date of the attempt. It defaults to today.
   - **Method**: Select how the attempt was done.
   - **Score** _(required)_: Enter the score of the attempt.
   - **Note**: Enter a remark about the attempt.
6. Click another cell of the row to confirm the score.
7. Click **Save**.

## Post-Condition

- The attempt is listed in the **Attempts** tab.
- **Final Score** and **Result** are recalculated with the **Final Score Rule** of the
  company: the initial score capped at the minimum score, the highest attempt, or the
  last attempt.
- Saving is rejected when the remedial is not **On Progress**, or when the number of
  attempts exceeds **Maximum Attempts**.
