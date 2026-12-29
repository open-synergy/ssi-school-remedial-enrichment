# Create the Remedials and Enrichments of a Subject with Sub Subjects

> **Module:** `ssi_school_remedial_enrichment_sub_subject`\
> **Model:** `create_remedial_enrichment`\
> **Menu:** School > Classroom > Remedial & Enrichment > Create from Report Card\
> **Actor:** user in group `User` (School Remedial) or `User` (School Enrichment)\
> **State:** `—` → `draft`

## Pre-Condition

- **Record:** A **Report Card Line** of the academic term is scored, its report card is
  not cancelled, and its subject has a **Minimum Score** greater than zero.
- **Data:** The subject is split into sub subjects, and each sub subject has its own
  **Main** teacher with a teaching assignment line, with that **Sub Subject**, for the
  subject class group of the student or for the homeroom in the academic term.
- **Config:** The **Enrichment Threshold Method** and the **Enrichment Threshold Value**
  are set in **Settings**, in the _Remedial & Enrichment_ block.
- **Config:** An active `sequence.template` and an active `approval.template` exist for
  the remedial and for the enrichment.
- **Access:** User is in group `User` (School Remedial) for the remedials and in group
  `User` (School Enrichment) for the enrichments.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Create from Report Card**
   menu.
2. Fill in the fields of the dialog:
   - **Academic Term** _(required)_: Select the academic term of the report cards.
3. Click the **Load Proposal** button.
4. Check the proposals in the list. There is one proposal for each sub subject of the
   subject, with the **Sub Subject** column filled.
5. Click the **Create Documents** button.

## Post-Condition

- A **Draft** remedial is created for each sub subject of a scored line under its
  **Minimum Score**, and a **Draft** enrichment for each sub subject of a line that
  reaches the enrichment threshold. The list of the new documents is shown with the
  **Sub Subject** of each of them.
- The **Subject Teacher** of each document is the main teacher of its sub subject.
- A subject without sub subjects gets one proposal without a sub subject, with the main
  teacher of the subject.
- A student that already has an active document of the same type for the sub subject and
  the term is not proposed again.
