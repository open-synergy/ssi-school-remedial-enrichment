# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestCreateRemedialEnrichmentSubSubject(  # pylint: disable=too-few-public-methods
    YamlTransactionCase
):
    """Cover the remedials and enrichments of a split subject."""

    def test_create_remedial_enrichment_sub_subject(self):
        """Run the sub subject remedial and enrichment scenarios."""
        self.run_yaml_scenario("test_create_remedial_enrichment_sub_subject.yaml")
