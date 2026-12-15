# Create Remedial

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial`\
> **Menu:** School > Classroom > Remedial & Enrichment > Remedial\
> **Actor:** user in group `User` (School Remedial)\
> **State:** `—` → `draft`

## Pre-Condition

- **Record:** A **Report Card Line** of a scored subject exists whose report card is not
  cancelled.
- **Data:** The **Main** teacher of the subject has a teaching assignment line for the
  homeroom of the student in the academic term.
- **Config:** The **Final Score Rule** and the **Maximum Attempts** are set in
  **Settings**; an active `sequence.template` and an active `approval.template` exist
  for this model.
- **Config:** The student has no other active remedial for the same subject in the same
  academic term.
- **Access:** User is in group `User` (School Remedial) and in a data ownership group
  such as `All` (School Remedial) to see records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Remedial** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Report Card Line** _(required)_: Select the report card line of the subject the
     student has to repeat. Only scored lines of report cards that are not cancelled are
     offered.
   - **Teacher** _(required)_: Check the subject teacher that is filled in from the
     teaching assignment, or select another one.
4. Optionally fill in **Date** and open the **Remedial** tab:
   - **Remedial Method**: Select how the student will repeat the subject.
   - **Deadline**: Enter the date the remedial has to be finished.
   - **Learning Objectives**: Select the learning objectives to repeat.
5. Click **Save**.

## Post-Condition

- A new Remedial record is created in **Draft** status.
- **Student**, **Class Group**, **Academic Term**, **Subject**, **Initial Score** and
  **Minimum Score** are filled in from the report card line. The initial score stays as
  it was even when the report card line changes later.
- **Final Score** equals the **Initial Score** and **Result** is **Not Passed** while
  the initial score is below the minimum score.
- The document number stays `/` until the remedial is approved.
- Saving is rejected when the student already has an active remedial for the same
  subject in the same academic term.
