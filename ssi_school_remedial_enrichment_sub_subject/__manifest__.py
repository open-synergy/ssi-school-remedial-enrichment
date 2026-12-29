# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "School Remedial and Enrichment - Sub Subject",
    "version": "14.0.1.0.0",
    "website": "https://simetri-sinergi.id",
    # pylint: disable=line-too-long
    "author": "PT. Simetri Sinergi Indonesia, OpenSynergy Indonesia, Odoo Community Association (OCA)",  # noqa: B950
    # pylint: enable=line-too-long
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "auto_install": False,
    "depends": [
        "ssi_school_remedial_enrichment",
        "ssi_school_academic_sub_subject",
        "web_tour",
    ],
    "data": [
        "wizards/create_remedial_enrichment.xml",
        "views/school_remedial.xml",
        "views/school_enrichment.xml",
        "views/assets.xml",
    ],
    "demo": [],
}
