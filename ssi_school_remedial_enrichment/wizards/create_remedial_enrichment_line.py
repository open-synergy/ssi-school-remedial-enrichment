# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class CreateRemedialEnrichmentLine(models.TransientModel):
    """One proposed remedial or enrichment of the wizard.

    A proposal line points to one scored line of a report card and
    says which document the wizard would make for it. The user ticks
    the lines to create and unticks the others. The score of the
    report card line is only shown and is never written.
    """

    _name = "create_remedial_enrichment_line"
    _description = "Create Remedial and Enrichment Line"
    _order = "document_type, id"

    wizard_id = fields.Many2one(
        string="Wizard",
        comodel_name="create_remedial_enrichment",
        required=True,
        ondelete="cascade",
        help="Wizard the proposal belongs to.",
    )
    report_card_line_id = fields.Many2one(
        string="Report Card Line",
        comodel_name="school_report_card_line",
        required=True,
        ondelete="cascade",
        help="Scored line of the report card the document is made for.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        related="report_card_line_id.student_id",
        readonly=True,
        help="Student of the report card line.",
    )
    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        related="report_card_line_id.homeroom_id",
        readonly=True,
        help="Homeroom of the report card line.",
    )
    subject_id = fields.Many2one(
        string="Subject",
        comodel_name="school_subject",
        related="report_card_line_id.subject_id",
        readonly=True,
        help="Subject of the report card line.",
    )
    sub_subject_id = fields.Many2one(
        string="Sub Subject",
        comodel_name="school_sub_subject",
        readonly=True,
        help="Part of the subject the document is made for. Empty when "
        "the subject is not split.",
    )
    final_score = fields.Float(
        string="Final Score",
        related="report_card_line_id.final_score",
        readonly=True,
        help="Final score of the report card line.",
    )
    minimum_score = fields.Float(
        string="Minimum Score",
        related="report_card_line_id.minimum_score",
        readonly=True,
        help="Minimum score (KKM) of the report card line.",
    )
    document_type = fields.Selection(
        string="Document Type",
        selection=[
            ("remedial", "Remedial"),
            ("enrichment", "Enrichment"),
        ],
        required=True,
        help="Document the wizard makes for this line. Remedial is "
        "proposed for a score under the minimum score and enrichment "
        "for a score at or above the enrichment threshold.",
    )
    selected = fields.Boolean(
        string="Create",
        default=True,
        help="Tick to make the document for this line when the "
        "wizard creates the documents.",
    )
