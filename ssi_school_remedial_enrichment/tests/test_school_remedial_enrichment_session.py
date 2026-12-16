# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolRemedialEnrichmentSession(  # pylint: disable=too-few-public-methods
    YamlTransactionCase
):
    """Cover the ``school_remedial_enrichment_session`` transaction.

    The scenarios fill the participants of remedial and enrichment
    sessions from the documents on progress, record the attendance of
    each participant, reject invalid attendance lines and times,
    require an attendance before the confirmation, run the approval
    workflow and check the record rules.
    """

    def test_school_remedial_enrichment_session(self):
        """Run the remedial and enrichment session scenarios."""
        self.run_yaml_scenario("test_school_remedial_enrichment_session.yaml")
