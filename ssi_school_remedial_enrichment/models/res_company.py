# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models

from .school_remedial import FINAL_SCORE_RULES


class ResCompany(models.Model):
    _inherit = "res.company"

    # Remedial settings of the company. They are edited in the
    # Settings screen and read by ``school_remedial``.
    remedial_final_score_rule = fields.Selection(
        string="Remedial Final Score Rule",
        selection=FINAL_SCORE_RULES,
        default="cap_minimum",
        required=True,
        help="Rule that decides the final score of a remedial from its "
        "attempts. The initial score of the remedial is never "
        "overwritten, whatever the rule.",
    )
    remedial_max_attempt = fields.Integer(
        string="Remedial Maximum Attempts",
        default=3,
        help="Maximum number of attempts one remedial may record. Zero "
        "means there is no limit.",
    )
