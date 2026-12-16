# Create the Remedials and Enrichments from the Report Card

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `create_remedial_enrichment`\
> **Menu:** School > Classroom > Remedial & Enrichment > Create from Report Card\
> **Actor:** user in group `User` (School Remedial) or `User` (School Enrichment)\
> **State:** `—` → `draft`

## Pre-Condition

- **Record:** A **Report Card Line** of the academic term is scored, its report card is
  not cancelled, and its subject has a **Minimum Score** greater than zero.
- **Data:** The **Main** teacher of the subject has a teaching assignment line for the
  homeroom of the student in the academic term.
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
   - **Homeroom**: Select a homeroom to limit the proposal to it.
   - **Subject**: Select a subject to limit the proposal to it.
   - **Document Type** _(required)_: Select **Remedial**, **Enrichment** or **Remedial
     and Enrichment**.
3. Click the **Load Proposal** button.
4. Check the proposals in the list. Untick **Create** on the lines that must not be
   made.
5. Click the **Create Documents** button.

## Post-Condition

- A **Draft** remedial is created for each ticked proposal of type **Remedial**, and a
  **Draft** enrichment for each ticked proposal of type **Enrichment**. The list of the
  new remedials is shown, or the list of the new enrichments when no remedial was made.
- The proposal holds a remedial for every scored line under its **Minimum Score**, and
  an enrichment for every line that reaches the enrichment threshold. Lines without a
  **Minimum Score**, not scored, or of a cancelled report card are not proposed.
- The enrichments are made without a **Challenge**; fill it in before confirming them.
- A student that already has an active remedial or enrichment of the same type for the
  subject and the term is not proposed again, and clicking **Create Documents** again
  does not make a duplicate.
- The **Final Score** of the report card lines is not changed.
