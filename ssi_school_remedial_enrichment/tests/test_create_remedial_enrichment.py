# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestCreateRemedialEnrichment(  # pylint: disable=too-few-public-methods
    YamlTransactionCase
):
    """Cover the wizard that makes remedials and enrichments.

    The scenarios load the proposals for both threshold methods and the
    filters, create only the ticked proposals, run the wizard again
    without a duplicate, show the remedial on the report card line, save
    the enrichment threshold in the Settings and refuse a user without
    the groups of the documents.
    """

    def test_create_remedial_enrichment(self):
        """Run the create remedial and enrichment scenarios."""
        self.run_yaml_scenario("test_create_remedial_enrichment.yaml")
