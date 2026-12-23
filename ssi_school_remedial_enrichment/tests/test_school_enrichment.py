# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolEnrichment(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the ``school_enrichment`` transaction.

    The scenarios take the data of the report card line, run the
    approval workflow without changing the score, reject a duplicate
    active enrichment, require the result note, check the record
    rules and take the teacher of the subject class group of the
    student.
    """

    def test_school_enrichment(self):
        """Run the school enrichment scenarios."""
        self.run_yaml_scenario("test_school_enrichment.yaml")
