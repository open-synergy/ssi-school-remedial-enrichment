# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SchoolRemedial(models.Model):
    # Makes the remedial of a split subject per sub subject.
    _inherit = "school_remedial"

    sub_subject_id = fields.Many2one(
        string="Sub Subject",
        comodel_name="school_sub_subject",
        ondelete="restrict",
        domain="[('subject_id', '=', subject_id)]",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Part of the subject the remedial is made for. The main teacher of "
        "that part gives the remedial. Leave empty when the subject is not "
        "split.",
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Create the documents with the teacher of the sub subject.

        When a sub subject is given without a teacher, the teacher is
        filled with the main teacher of that sub subject before the
        parent fills the main teacher of the subject.

        :param list vals_list: values of the documents to create.
        :return: the created documents
        """
        for vals in vals_list:
            if (
                not vals.get("sub_subject_id")
                or not vals.get("report_card_line_id")
                or vals.get("teacher_id")
            ):
                continue
            line = (
                self.env["school_report_card_line"]
                .sudo()
                .browse(vals["report_card_line_id"])
            )
            sub_subject = (
                self.env["school_sub_subject"].sudo().browse(vals["sub_subject_id"])
            )
            teacher = line._get_sub_subject_main_teacher(sub_subject)
            if teacher:
                vals["teacher_id"] = teacher.id
        return super().create(vals_list)

    @api.onchange("report_card_line_id", "sub_subject_id")
    def onchange_teacher_id(self):
        """Fill the teacher of the sub subject or of the subject.

        Without a sub subject of the subject of the line the main teacher
        of the subject is used, as in the parent.
        """
        if not self.report_card_line_id:
            return
        line = self.report_card_line_id.sudo()
        sub_subject = self.sub_subject_id.sudo()
        if sub_subject and sub_subject.subject_id == line.subject_id:
            self.teacher_id = line._get_sub_subject_main_teacher(sub_subject)
        else:
            self.teacher_id = self._get_main_teacher(line)

    @api.constrains("sub_subject_id", "report_card_line_id")
    def _check_sub_subject(self):
        """Check that the sub subject belongs to the subject.

        :raises ValidationError: when the sub subject belongs to another
            subject than the report card line.
        """
        for record in self.sudo().filtered("sub_subject_id"):
            if record.sub_subject_id.subject_id != record.subject_id:
                error_message = (
                    _(
                        """
Context: Save remedial
Database ID: %s
Problem: The sub subject %s does not belong to the subject of the report card line.
Solution: Choose a sub subject of the subject, or leave the sub subject empty
"""
                    )
                    % (record.id, record.sub_subject_id.display_name)
                )
                raise ValidationError(error_message)

    # Overrides the parent without super(): the parent raises before the
    # sub subject could be taken into account. Without a sub subject the
    # result is the same as the parent.
    @api.constrains(
        "report_card_line_id",
        "student_id",
        "subject_id",
        "sub_subject_id",
        "academic_term_id",
        "state",
    )
    def _check_unique_active_remedial(self):
        """Check that a student has one active remedial per sub subject.

        A document is active when it is neither cancelled nor rejected.
        The check is made on the student, the subject, the sub subject
        and the academic term of the report card line.

        :raises ValidationError: when another active document exists for
            the same student, subject, sub subject and academic term.
        """
        for record in self:
            if record.state in ("cancel", "reject"):
                continue
            domain = [
                ("id", "!=", record.id),
                ("student_id", "=", record.student_id.id),
                ("subject_id", "=", record.subject_id.id),
                ("sub_subject_id", "=", record.sub_subject_id.id),
                ("academic_term_id", "=", record.academic_term_id.id),
                ("state", "not in", ("cancel", "reject")),
            ]
            if self.search_count(domain):
                error_message = (
                    _(
                        """
Context: Save remedial
Database ID: %s
Problem: This student already has an active remedial for this subject in this term
Solution: Open the existing remedial or cancel it before making a new one
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("objective_ids", "sub_subject_id")
    def _check_objective_sub_subject(self):
        """Check that the objectives belong to the sub subject.

        :raises ValidationError: when the remedial has a sub subject and
            a learning objective of another sub subject or without one.
        """
        for record in self.sudo().filtered("sub_subject_id"):
            wrong = record.objective_ids.filtered(
                lambda r, s=record.sub_subject_id: r.sub_subject_id != s
            )
            if wrong:
                error_message = (
                    _(
                        """
Context: Save remedial
Database ID: %s
Problem: A learning objective does not belong to the sub subject of the remedial.
Solution: Choose learning objectives of the sub subject %s only
"""
                    )
                    % (record.id, record.sub_subject_id.display_name)
                )
                raise ValidationError(error_message)
