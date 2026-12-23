# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolRemedial(YamlTransactionCase):  # pylint: disable=too-few-public-methods
    """Cover the ``school_remedial`` transaction and its attempts.

    The scenarios take the data of the report card line, run the
    approval workflow, apply the three final score rules, limit the
    attempts, reject a duplicate active remedial, require the follow-up
    note, check the record rules, save the company settings and take
    the teacher of the subject class group of the student.
    """

    def test_school_remedial(self):
        """Run the school remedial scenarios."""
        self.run_yaml_scenario("test_school_remedial.yaml")
