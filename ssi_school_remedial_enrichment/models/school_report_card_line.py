# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models

REMEDIAL_STATES = [
    ("draft", "Draft"),
    ("confirm", "Waiting for Approval"),
    ("reject", "Rejected"),
    ("open", "On Progress"),
    ("done", "Done"),
    ("cancel", "Cancelled"),
]


class SchoolReportCardLine(models.Model):
    _inherit = "school_report_card_line"

    # Remedial information of the line, shown on the report card.

    remedial_ids = fields.One2many(
        string="Remedials",
        comodel_name="school_remedial",
        inverse_name="report_card_line_id",
        readonly=True,
        help="Remedials made from this line of the report card.",
    )
    remedial_state = fields.Selection(
        string="Remedial Status",
        selection=REMEDIAL_STATES,
        compute="_compute_remedial_info",
        compute_sudo=True,
        help="Status of the latest remedial of this line that is "
        "neither cancelled nor rejected. It is empty when the line has "
        "no such remedial. It is shown only; it never changes the "
        "score of the report card.",
    )
    remedial_final_score = fields.Float(
        string="Remedial Final Score",
        compute="_compute_remedial_info",
        compute_sudo=True,
        help="Final score of the latest remedial of this line that is "
        "neither cancelled nor rejected, or 0 when there is none. The "
        "Final Score of the line itself is not changed.",
    )

    @api.depends(
        "remedial_ids.state",
        "remedial_ids.final_score",
        "remedial_ids.date",
    )
    def _compute_remedial_info(self):
        """Show the status and the final score of the active remedial.

        The latest remedial that is neither cancelled nor rejected is
        used. Without one the status is empty and the score is 0.
        """
        for record in self:
            remedials = record.remedial_ids.filtered(
                lambda r: r.state not in ("cancel", "reject")
            ).sorted(key=lambda r: (r.date, r.id), reverse=True)
            latest = remedials[:1]
            record.remedial_state = latest.state if latest else False
            record.remedial_final_score = latest.final_score if latest else 0.0

    def _get_study_group_main_teacher(self):
        """Return the main teacher of the subject class group of the line.

        The group is the one named by the subject choice of the
        enrollment of the report card, for the subject and the academic
        term of the line. The teacher is taken from the running teaching
        assignment line with the main role of that group, whose
        assignment is neither terminated nor cancelled. The records are
        read as the superuser, because the subject teacher cannot read
        the report card header.

        :return: a ``school_teacher`` record, empty when the student is
            in no group or the group has no main teaching line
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
        if not choice:
            return self.env["school_teacher"]
        assignment_line = (
            self.env["school_teaching_assignment_line"]
            .sudo()
            .search(
                [
                    ("study_group_id", "=", choice.study_group_id.id),
                    ("role", "=", "main"),
                    ("ended", "=", False),
                    ("assignment_id.state", "not in", ["terminate", "cancel"]),
                ],
                limit=1,
            )
        )
        return assignment_line.teacher_id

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
