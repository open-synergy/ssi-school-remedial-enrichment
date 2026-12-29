# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class CreateRemedialEnrichmentLine(models.TransientModel):
    # Sub subject of a proposed document.
    _inherit = "create_remedial_enrichment_line"

    sub_subject_id = fields.Many2one(
        string="Sub Subject",
        comodel_name="school_sub_subject",
        readonly=True,
        help="Part of the subject the document is made for. Empty when "
        "the subject is not split.",
    )
