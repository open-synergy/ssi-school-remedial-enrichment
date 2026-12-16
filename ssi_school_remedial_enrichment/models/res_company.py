# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models

from .school_remedial import FINAL_SCORE_RULES

ENRICHMENT_THRESHOLD_METHODS = [
    ("fixed", "Fixed Score"),
    ("above_minimum", "Above Minimum Score"),
]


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
        "overwritten, whatever the rule. A change only applies to "
        "remedials that are not Done yet.",
    )
    remedial_max_attempt = fields.Integer(
        string="Remedial Maximum Attempts",
        default=3,
        help="Maximum number of attempts one remedial may record. Zero "
        "means there is no limit.",
    )
    enrichment_threshold_method = fields.Selection(
        string="Enrichment Threshold Method",
        selection=ENRICHMENT_THRESHOLD_METHODS,
        default="above_minimum",
        required=True,
        help="How the score that earns an enrichment proposal is "
        "decided. Fixed Score uses the threshold value as the score. "
        "Above Minimum Score adds the threshold value to the minimum "
        "score of each report card line.",
    )
    enrichment_threshold_value = fields.Float(
        string="Enrichment Threshold Value",
        default=10.0,
        help="Score used by the threshold method. With Fixed Score it "
        "is the score itself; with Above Minimum Score it is the "
        "margin added to the minimum score of the line.",
    )
