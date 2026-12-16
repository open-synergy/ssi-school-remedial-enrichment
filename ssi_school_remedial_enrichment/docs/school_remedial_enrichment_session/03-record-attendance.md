# Record Attendance of Remedial and Enrichment Session

> **Module:** `ssi_school_remedial_enrichment`\
> **Model:** `school_remedial_enrichment_session`\
> **Menu:** School > Classroom > Remedial & Enrichment > Session\
> **Actor:** user in group `User` (School Remedial & Enrichment Session)\
> **State:** `draft` (unchanged)\
> **Requires:** `02-fill-participants`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** The session has attendance lines, or the actor adds them in this flow.
- **Access:** User is in group `User` (School Remedial & Enrichment Session) and in a
  data ownership group such as `All` (School Remedial & Enrichment Session) to see
  records of other users.

## Flow

1. Open the **School > Classroom > Remedial & Enrichment > Session** menu.
2. Open the session to record the attendance for.
3. Click the **Edit** button.
4. Open the **Attendances** tab.
5. Click **Add a line**, and fill in the new row of the list:
   - **Remedial** or **Enrichment** _(required)_: Select the document of the
     participant. Only documents that are on progress with the subject and the academic
     term of the session are offered.
   - **Attendance** _(required)_: Select **Present**, **Sick**, **Excused** or
     **Absent**.
   - **Note**: Enter a remark about the attendance.
6. Click another cell of the row to confirm the value.
7. Click **Save**.

## Post-Condition

- The attendance is listed in the **Attendances** tab, with the student of the document.
- **Attendee Count** equals the number of lines whose attendance is **Present**.
- Saving is rejected when the document is of the other type, has another subject or
  academic term, is already in the session, or is not on progress.
