# Approve Enrichment

> **Module:** `ssi_school_enrichment_enrichment`\
> **Model:** `school_enrichment`\
> **Menu:** School > Classroom > Enrichment & Enrichment > Enrichment\
> **Actor:** approver of the approval level\
> **State:** `confirm` → `open`\
> **Requires:** `02-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` grants `approve_ok` for state `confirm`; the
  actor is an active approver of the document.
- **Access:** User is the active approver.

## Flow

1. Open the **School > Classroom > Enrichment & Enrichment > Enrichment** menu.
2. Open the enrichment to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **On Progress**, shown on the statusbar, when every approval level
  is fulfilled.
- A document number is assigned.
- The **Result Note** can now be filled in the **Enrichment** tab.
