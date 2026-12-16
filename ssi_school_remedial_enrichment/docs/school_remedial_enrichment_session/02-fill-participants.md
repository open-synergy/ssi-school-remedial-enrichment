# Fill Participants of Remedial and Enrichment Session

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** user in group `User` (School Remedial & Enrichment Session)\
> **State:** `draft` (unchanged)\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, and **Type**, **Academic Term** and **Subject** are
  filled in.
- **Data:** At least one remedial (for a **Remedial** session) or enrichment (for an
  **Enrichment** session) of the same subject and academic term is **On Progress**.
- **Access:** User is in group `User` (School Remedial & Enrichment Session) and in a
  data ownership group such as `All` (School Remedial & Enrichment Session) to see
  records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Open the session to fill.
3. Click the **Fill Participants** button.

## Post-Condition

- The **Attendances** tab lists one line for each remedial or enrichment that is **On
  Progress** with the subject and the academic term of the session, with **Attendance**
  set to **Present**.
- Documents that are in Draft, on another subject, or of the other type are not added.
- Clicking the button again does not add a participant twice.
