# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, models


class SchoolReportCardLine(models.Model):
    _inherit = "school_report_card_line"

    # The line has no name of its own, so the dropdown of a remedial
    # could only show ``school_report_card_line,<id>``. It shows the
    # student and the subject instead, and searches by both.

    def name_get(self):
        """Show the student and the subject of the line.

        :return: list of ``(id, display name)`` pairs
        :rtype: list
        """
        result = []
        for record in self.sudo():
            name = "%s - %s" % (
                record.student_id.display_name or "",
                record.subject_id.display_name or "",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name="", args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search the lines by the student or the subject.

        :param name: text typed by the user
        :param args: extra domain
        :param operator: comparison operator of the text
        :param limit: maximum number of results
        :param name_get_uid: user used to compute the display names
        :return: list of ids
        :rtype: list
        """
        args = list(args or [])
        if name:
            args = [
                "|",
                ("subject_id.name", operator, name),
                ("student_id.name", operator, name),
            ] + args
        return self._search(args, limit=limit, access_rights_uid=name_get_uid)
