# Create Remedial and Enrichment Session

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** user in group `User` (School Remedial & Enrichment Session)\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** An **Academic Term** and a **Subject** exist.
- **Config:** An active `sequence.template` and an active `approval.template` exist for
  this model.
- **Access:** User is in group `User` (School Remedial & Enrichment Session) and in a
  data ownership group such as `All` (School Remedial & Enrichment Session) to see
  records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Type** _(required)_: Keep **Remedial** or select **Enrichment**. It decides which
     documents are taken as participants.
   - **Academic Term** _(required)_: Select the academic term of the session.
   - **Subject** _(required)_: Select the subject taught in the session.
   - **Subject Teacher** _(required)_: Check the teacher that is filled in from your
     user, or select another one.
   - **Date** _(required)_: Enter the date of the session. It defaults to today.
   - **Start Time** _(required)_: Enter the start time of the session.
   - **End Time** _(required)_: Enter the end time. It must be later than the start
     time.
4. Optionally fill in **Location** and open the **Session** tab to fill in **Material**.
5. Click **Save**.

## Post-Condition

- A new session record is created in **Draft** status.
- The document number stays `/` until the session is approved.
- Saving is rejected when **End Time** is not later than **Start Time**.
