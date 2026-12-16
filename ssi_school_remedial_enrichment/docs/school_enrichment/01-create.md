# Create Enrichment

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_enrichment`\
> **Menu:** School > Classroom > Remedial & Enrichment > Enrichment\
> **Actor:** user in group `User` (School Enrichment)\
> **State:** `—` → `draft`

## Pre-Condition

- **Record:** A **Report Card Line** of a scored subject exists whose report card is not
  cancelled.
- **Data:** The **Main** teacher of the subject has a teaching assignment line for the
  homeroom of the student in the academic term.
- **Config:** An active `sequence.template` and an active `approval.template` exist for
  this model.
- **Config:** The student has no other active enrichment for the same subject in the
  same academic term.
- **Access:** User is in group `User` (School Enrichment) and in a data ownership group
  such as `All` (School Enrichment) to see records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Enrichment** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Report Card Line** _(required)_: Select the report card line of the subject the
     student gets the enrichment for. Only scored lines of report cards that are not
     cancelled are offered.
   - **Teacher** _(required)_: Check the subject teacher that is filled in from the
     teaching assignment, or select another one.
4. Optionally fill in **Date** and **Deadline**, and in the **Enrichment** tab describe
   the additional challenge given to the student. The **Challenge** can stay empty in
   Draft, but it must be filled before the enrichment is confirmed.
5. Click **Save**.

## Post-Condition

- A new Enrichment record is created in **Draft** status.
- **Student**, **Homeroom**, **Academic Term**, **Subject** and **Initial Score** are
  filled in from the report card line. The initial score stays as it was even when the
  report card line changes later.
- The document number stays `/` until the enrichment is approved.
- Saving is rejected when the student already has an active enrichment for the same
  subject in the same academic term.
