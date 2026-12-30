# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError

DOCUMENT_MODELS = {
    "remedial": "school_remedial",
    "enrichment": "school_enrichment",
}


class CreateRemedialEnrichment(models.TransientModel):
    """Propose and create remedials and enrichments from report cards.

    The user chooses an academic term and, if wanted, a homeroom, a
    subject and the type of document. The wizard proposes a remedial
    for each scored line of a report card whose final score is under
    the minimum score, and an enrichment for each line whose final
    score reaches the enrichment threshold set on the company. Lines
    without a minimum score, not yet scored, or of a cancelled report
    card are not proposed, and neither are lines whose student already
    has an active document of the same type for the subject, sub
    subject and term. A subject split into sub subjects gets one
    proposal per sub subject.
    The user ticks the proposals and the wizard makes the documents in
    draft. The scores of the report card are never written.
    """

    _name = "create_remedial_enrichment"
    _description = "Create Remedial and Enrichment from Report Card"

    academic_term_id = fields.Many2one(
        string="Academic Term",
        comodel_name="school_academic_term",
        required=True,
        help="Academic term of the report card lines to propose from.",
    )
    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        domain="[('academic_term_id', '=', academic_term_id)]",
        help="Limit the proposal to the report cards of this homeroom.",
    )
    subject_id = fields.Many2one(
        string="Subject",
        comodel_name="school_subject",
        help="Limit the proposal to this subject.",
    )
    document_type = fields.Selection(
        string="Document Type",
        selection=[
            ("remedial", "Remedial"),
            ("enrichment", "Enrichment"),
            ("both", "Remedial and Enrichment"),
        ],
        required=True,
        default="both",
        help="Type of document to propose.",
    )
    line_ids = fields.One2many(
        string="Proposals",
        comodel_name="create_remedial_enrichment_line",
        inverse_name="wizard_id",
        help="Documents proposed from the report card lines. Untick "
        "the lines that must not be made.",
    )

    @api.onchange("academic_term_id")
    def onchange_academic_term_id(self):
        """Clear the homeroom that does not belong to the new term."""
        self.homeroom_id = False

    def action_load_proposal(self):
        """Fill the proposals again and show the wizard.

        The previous proposals are replaced by the ones that match the
        academic term, the homeroom, the subject and the document type
        now chosen.

        :return: an ``ir.actions.act_window`` dict reopening the wizard
        """
        for record in self.sudo():
            result = record._load_proposal()
        return result

    def _load_proposal(self):
        """Replace the proposals and build the action reopening the wizard.

        Side effect: deletes the proposal lines and creates new ones.

        :return: an ``ir.actions.act_window`` dict reopening the wizard
        """
        self.ensure_one()
        self.line_ids.unlink()
        self.env["create_remedial_enrichment_line"].create(
            self._prepare_proposal_values()
        )
        return {
            "type": "ir.actions.act_window",
            "name": _("Create from Report Card"),
            "res_model": self._name,
            "res_id": self.id,
            "view_mode": "form",
            "target": "new",
        }

    def action_create_document(self):
        """Create the remedials and enrichments of the ticked proposals.

        The documents are made in draft with the rights of the user,
        so the access rules of the remedial and the enrichment apply.

        :return: an ``ir.actions.act_window`` dict listing the new
            documents; the remedials when any was made, otherwise the
            enrichments
        """
        for record in self.sudo():
            result = record._create_document()
        return result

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

    def _raise_error(self, context, problem, solution):
        """Raise a ``UserError`` in the structured message format.

        :param str context: what the user was doing
        :param str problem: what is wrong
        :param str solution: what the user can do about it
        :raises UserError: always
        """
        self.ensure_one()
        error_message = (
            _(
                """
Context: %s
Database ID: %s
Problem: %s
Solution: %s
"""
            )
            % (context, self.id, problem, solution)
        )
        raise UserError(error_message)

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

    def _get_enrichment_threshold(self, line):
        """Return the score from which a line earns an enrichment.

        The company decides: with the fixed method it is the value of
        the company, otherwise the minimum score of the line plus the
        value of the company.

        :param line: a ``school_report_card_line`` record
        :return: the enrichment threshold of the line
        :rtype: float
        """
        company = self.env.company
        if company.enrichment_threshold_method == "fixed":
            return company.enrichment_threshold_value
        return line.minimum_score + company.enrichment_threshold_value

    def _get_report_card_lines(self):
        """Search the report card lines the proposal is made from.

        Only scored lines of report cards that are not cancelled and
        whose subject has a minimum score are used.

        :return: a ``school_report_card_line`` recordset
        """
        self.ensure_one()
        domain = [
            ("academic_term_id", "=", self.academic_term_id.id),
            ("is_scored", "=", True),
            ("report_card_state", "!=", "cancel"),
            ("minimum_score", ">", 0),
        ]
        if self.homeroom_id:
            domain.append(("homeroom_id", "=", self.homeroom_id.id))
        if self.subject_id:
            domain.append(("subject_id", "=", self.subject_id.id))
        return self.env["school_report_card_line"].sudo().search(domain)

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

    def _prepare_document_values(self, row):
        """Build the values of the document made for a proposal line.

        Extension point. The sub subject is taken from the proposal; the
        student, the scores and the teacher are taken from the report
        card line by the document itself.

        :param row: a ``create_remedial_enrichment_line`` record
        :return: dict of values of the new document
        :rtype: dict
        """
        return {
            "report_card_line_id": row.report_card_line_id.id,
            "sub_subject_id": row.sub_subject_id.id,
        }
