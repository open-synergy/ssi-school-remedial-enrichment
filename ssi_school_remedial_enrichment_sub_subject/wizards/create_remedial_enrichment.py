# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, models

from odoo.addons.ssi_school_remedial_enrichment.wizards.create_remedial_enrichment import (  # noqa: B950
    DOCUMENT_MODELS,
)


class CreateRemedialEnrichment(models.TransientModel):
    # Proposes and creates one document per sub subject.
    _inherit = "create_remedial_enrichment"

    # Overrides the parent without super(): the key of the parent is the
    # pair of student and subject.
    def _get_active_pairs(self, model):
        """Return the keys of the documents that are active.

        A document is active when it is neither cancelled nor rejected.
        Only the documents of the academic term of the wizard are
        searched.

        :param str model: ``school_remedial`` or ``school_enrichment``
        :return: set of ``(student id, subject id, sub subject id)``
            tuples, the last one False without a sub subject
        :rtype: set
        """
        self.ensure_one()
        documents = (
            self.env[model]
            .sudo()
            .search(
                [
                    ("academic_term_id", "=", self.academic_term_id.id),
                    ("state", "not in", ("cancel", "reject")),
                ]
            )
        )
        return {
            (doc.student_id.id, doc.subject_id.id, doc.sub_subject_id.id)
            for doc in documents
        }

    # Overrides the parent without super(): the parent makes one proposal
    # per report card line.
    def _prepare_proposal_values(self):
        """Build the values of the proposal lines.

        A line under its minimum score gets a remedial, a line from its
        enrichment threshold gets an enrichment, and lines in between get
        nothing. A subject split into sub subjects with main teachers
        gets one proposal per sub subject. Proposals whose student
        already has an active document for the same sub subject are left
        out.

        :return: list of value dicts of ``create_remedial_enrichment_line``
        :rtype: list
        """
        self.ensure_one()
        wanted = ("remedial", "enrichment")
        if self.document_type != "both":
            wanted = (self.document_type,)
        active = {
            doc_type: self._get_active_pairs(DOCUMENT_MODELS[doc_type])
            for doc_type in wanted
        }
        result = []
        for line in self._get_report_card_lines():
            if line.final_score < line.minimum_score:
                doc_type = "remedial"
            elif line.final_score >= self._get_enrichment_threshold(line):
                doc_type = "enrichment"
            else:
                continue
            if doc_type not in wanted:
                continue
            sub_ids = line._get_main_sub_subjects().ids or [False]
            for sub_id in sub_ids:
                key = (line.student_id.id, line.subject_id.id, sub_id)
                if key in active[doc_type]:
                    continue
                result.append(
                    {
                        "wizard_id": self.id,
                        "report_card_line_id": line.id,
                        "document_type": doc_type,
                        "sub_subject_id": sub_id,
                    }
                )
        return result

    # Overrides the parent without super(): the key and the teacher check
    # of the parent ignore the sub subject.
    def _create_document(self):
        """Create a draft document for each ticked proposal.

        A proposal whose student already has an active document of the
        same type for the subject, sub subject and term is skipped.

        Side effect: creates ``school_remedial`` and
        ``school_enrichment`` records in draft.

        :return: an ``ir.actions.act_window`` dict listing the new
            documents
        :raises UserError: when no proposal is ticked, when a subject or
            sub subject has no main teacher, or when every ticked proposal
            already has an active document
        """
        self.ensure_one()
        selected = self.line_ids.filtered("selected")
        if not selected:
            self._raise_error(
                _("Create documents"),
                _("No proposal is ticked"),
                _("Load the proposal and tick at least one line"),
            )
        active = {
            doc_type: self._get_active_pairs(model)
            for doc_type, model in DOCUMENT_MODELS.items()
        }
        created = {model: self.env[model] for model in DOCUMENT_MODELS.values()}
        for row in selected:
            line = row.report_card_line_id
            sub_subject = row.sub_subject_id
            model = DOCUMENT_MODELS[row.document_type]
            key = (line.student_id.id, line.subject_id.id, sub_subject.id)
            if key in active[row.document_type]:
                continue
            if sub_subject:
                teacher = line._get_sub_subject_main_teacher(sub_subject)
                missing = sub_subject
            else:
                teacher = self.env[model]._get_main_teacher(line)
                missing = line.subject_id
            if not teacher:
                self._raise_error(
                    _("Create documents"),
                    _("The subject %s has no main teacher in the homeroom")
                    % (missing.display_name,),
                    _(
                        "Add the main teacher in the teaching assignment, "
                        "then create the documents again"
                    ),
                )
            document = (
                self.env[model]
                .with_user(self.env.uid)
                .create(self._prepare_document_values(row))
            )
            active[row.document_type].add(key)
            created[model] |= document
        result_model = "school_remedial"
        if not created[result_model]:
            result_model = "school_enrichment"
        if not created[result_model]:
            self._raise_error(
                _("Create documents"),
                _("Every ticked line already has an active document"),
                _("Load the proposal again to see the lines still open"),
            )
        return {
            "type": "ir.actions.act_window",
            "name": self.env[result_model]._description,
            "res_model": result_model,
            "view_mode": "tree,form",
            "domain": [("id", "in", created[result_model].ids)],
            "target": "current",
        }

    def _prepare_document_values(self, row):
        """Add the sub subject of the proposal to the document values.

        :param row: a ``create_remedial_enrichment_line`` record
        :return: dict of values of the new document
        :rtype: dict
        """
        result = super()._prepare_document_values(row)
        result["sub_subject_id"] = row.sub_subject_id.id
        return result
