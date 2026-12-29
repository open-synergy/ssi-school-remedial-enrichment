# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, models


class SchoolReportCardLine(models.Model):
    # Sub subjects of the main teachers of the line.
    _inherit = "school_report_card_line"

    def _get_sub_subject_study_group(self):
        """Return the subject class group chosen by the student.

        It is found the same way as in
        ``_get_study_group_main_teacher``: the group named by the subject
        choice of the enrollment of the report card, for the subject and
        the academic term of the line.

        :return: a ``school_study_group`` record, empty when the student
            chose no group
        """
        self.ensure_one()
        choice = (
            self.env["school_enrollment_subject"]
            .sudo()
            .search(
                [
                    (
                        "enrollment_id",
                        "=",
                        self.sudo().report_card_id.enrollment_id.id,
                    ),
                    ("subject_id", "=", self.subject_id.id),
                    ("study_group_id", "!=", False),
                    (
                        "study_group_id.academic_term_id",
                        "=",
                        self.academic_term_id.id,
                    ),
                ],
                limit=1,
            )
        )
        return choice.study_group_id

    @api.model
    def _search_main_teaching_lines(self, domain, limit=None):
        """Search the running teaching lines with the main role.

        A line is running when it is not ended and its assignment is
        neither terminated nor cancelled. Records are read as superuser.

        :param list domain: extra domain on the teaching lines
        :param int limit: maximum number of lines
        :return: a ``school_teaching_assignment_line`` recordset
        """
        base_domain = [
            ("role", "=", "main"),
            ("ended", "=", False),
            ("assignment_id.state", "not in", ["terminate", "cancel"]),
        ]
        return (
            self.env["school_teaching_assignment_line"]
            .sudo()
            .search(base_domain + domain, limit=limit)
        )

    def _get_homeroom_teaching_domain(self):
        """Return the domain of the teaching lines of the homeroom.

        :return: domain on homeroom, subject and academic term of the
            report card line
        :rtype: list
        """
        self.ensure_one()
        return [
            ("homeroom_id", "=", self.homeroom_id.id),
            ("subject_id", "=", self.subject_id.id),
            ("academic_term_id", "=", self.academic_term_id.id),
        ]

    def _get_main_sub_subjects(self):
        """Return the sub subjects that have a main teacher for the line.

        The teaching lines of the chosen subject class group are used
        when the group has a main teaching line, otherwise the lines of
        the homeroom, subject and academic term.

        :return: a ``school_sub_subject`` recordset, empty when the
            subject is not split for this student
        """
        self.ensure_one()
        lines = self.env["school_teaching_assignment_line"].sudo()
        group = self._get_sub_subject_study_group()
        if group:
            lines = self._search_main_teaching_lines(
                [("study_group_id", "=", group.id)]
            )
        if not lines:
            lines = self._search_main_teaching_lines(
                self._get_homeroom_teaching_domain()
            )
        return lines.mapped("sub_subject_id").sorted("id")

    def _get_sub_subject_main_teacher(self, sub_subject):
        """Return the main teacher of a sub subject for the line.

        The teaching line of the chosen subject class group is used
        first, otherwise the line of the homeroom, subject and academic
        term.

        :param sub_subject: a ``school_sub_subject`` record
        :return: a ``school_teacher`` record, empty when the sub subject
            has no main teaching line
        """
        self.ensure_one()
        sub_domain = [("sub_subject_id", "=", sub_subject.id)]
        lines = self.env["school_teaching_assignment_line"].sudo()
        group = self._get_sub_subject_study_group()
        if group:
            lines = self._search_main_teaching_lines(
                [("study_group_id", "=", group.id)] + sub_domain, limit=1
            )
        if not lines:
            lines = self._search_main_teaching_lines(
                self._get_homeroom_teaching_domain() + sub_domain, limit=1
            )
        return lines.teacher_id
