# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "School Remedial and Enrichment",
    "version": "14.0.1.0.2",
    "website": "https://simetri-sinergi.id",
    # pylint: disable=line-too-long
    "author": "PT. Simetri Sinergi Indonesia, OpenSynergy Indonesia, Odoo Community Association (OCA)",  # noqa: B950
    # pylint: enable=line-too-long
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "ssi_school_academic",
        "ssi_decorator",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_open_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "web_tour",
    ],
    "data": [
        "security/ir_module_category/school_remedial.xml",
        "security/ir_module_category/school_enrichment.xml",
        "security/res_groups/school_remedial.xml",
        "security/res_groups/school_enrichment.xml",
        "security/ir_model_access/school_remedial.xml",
        "security/ir_model_access/school_enrichment.xml",
        "security/ir_rule/school_remedial.xml",
        "security/ir_rule/school_enrichment.xml",
        "ir_sequence/school_remedial.xml",
        "ir_sequence/school_enrichment.xml",
        "sequence_template/school_remedial.xml",
        "sequence_template/school_enrichment.xml",
        "approval_template/school_remedial.xml",
        "approval_template/school_enrichment.xml",
        "policy_template/school_remedial.xml",
        "policy_template/school_enrichment.xml",
        "menu.xml",
        "views/res_config_settings.xml",
        "views/school_remedial.xml",
        "views/school_enrichment.xml",
        "views/assets.xml",
    ],
    "demo": [],
}
