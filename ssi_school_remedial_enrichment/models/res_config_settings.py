# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    # No ``default_``/``group_``/``module_`` prefix on purpose: those
    # prefixes make res.config.settings demand ``default_model`` or
    # ``implied_group`` and the Settings form fails to open.
    remedial_final_score_rule = fields.Selection(
        string="Remedial Final Score Rule",
        related="company_id.remedial_final_score_rule",
        readonly=False,
        help="Rule that decides the final score of a remedial of the "
        "selected company. A change only applies to remedials that "
        "are not Done yet.",
    )
    remedial_max_attempt = fields.Integer(
        string="Remedial Maximum Attempts",
        related="company_id.remedial_max_attempt",
        readonly=False,
        help="Maximum number of attempts one remedial of the selected "
        "company may record. Zero means there is no limit.",
    )
    enrichment_threshold_method = fields.Selection(
        string="Enrichment Threshold Method",
        related="company_id.enrichment_threshold_method",
        readonly=False,
        help="How the score that earns an enrichment proposal is "
        "decided for the selected company.",
    )
    enrichment_threshold_value = fields.Float(
        string="Enrichment Threshold Value",
        related="company_id.enrichment_threshold_value",
        readonly=False,
        help="Score or margin used by the threshold method of the " "selected company.",
    )
