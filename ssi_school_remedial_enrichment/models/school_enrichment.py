# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolEnrichment(models.Model):
    """Represents the enrichment of one student for one subject.

    An enrichment is a transaction document made by the subject teacher
    from one scored line of a report card whose score is far above the
    minimum score (KKM). It is made in draft, confirmed, approved by
    the curriculum validator and thereby opened, and then finished or
    cancelled. It records the challenge given to the student and, when
    it is finished, the note of its result. The initial score is copied
    from the report card line when the enrichment is created and never
    changes. An enrichment never changes any score: the score of the
    report card line is never written. Only one active enrichment may
    exist for the same student, subject, sub subject and academic
    term.
    """

    _name = "school_enrichment"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_open",
        "mixin.transaction_confirm",
    ]
    _description = "School Enrichment"
    _order = "date desc, id desc"

    # Multiple approval attribute
    _approval_from_state = "draft"
    _approval_to_state = "open"
    _approval_state = "confirm"
    _after_approved_method = "action_open"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_open_button = False
    _automatically_insert_open_policy_fields = False
    _automatically_insert_multiple_approval_page = True

    # Attributes related to add element on form view automatically
    _statusbar_visible_label = "draft,confirm,open,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "done_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "action_done",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_open",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "open"

    # Redeclare the state selection so that the translation entries of
    # the state values belong to this module. The values and labels are
    # identical with the mixins, only the module is recorded.
    state = fields.Selection(
        selection_add=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("reject", "Rejected"),
            ("open", "On Progress"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        ondelete={
            "confirm": "set default",
            "reject": "set default",
            "open": "set default",
            "done": "set default",
            "cancel": "set default",
        },
    )

    company_id = fields.Many2one(
        string="Company",
        comodel_name="res.company",
        required=True,
        default=lambda self: self.env.company,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Company the enrichment belongs to.",
    )
    date = fields.Date(
        string="Date",
        required=True,
        default=fields.Date.context_today,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Date the enrichment is made.",
    )
    report_card_line_id = fields.Many2one(
        string="Report Card Line",
        comodel_name="school_report_card_line",
        required=True,
        ondelete="restrict",
        domain="[('is_scored', '=', True), " "('report_card_state', '!=', 'cancel')]",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Scored line of the report card the enrichment is made for. "
        "The student, homeroom, academic term, subject and initial "
        "score are taken from it.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        related="report_card_line_id.student_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Student of the selected report card line.",
    )
    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        related="report_card_line_id.homeroom_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Homeroom of the selected report card line.",
    )
    academic_term_id = fields.Many2one(
        string="Academic Term",
        comodel_name="school_academic_term",
        related="report_card_line_id.academic_term_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Academic term of the selected report card line.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        related="report_card_line_id.report_card_id.academic_year_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Academic year of the selected report card line.",
    )
    subject_id = fields.Many2one(
        string="Subject",
        comodel_name="school_subject",
        related="report_card_line_id.subject_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Subject of the selected report card line.",
    )
    sub_subject_id = fields.Many2one(
        string="Sub Subject",
        comodel_name="school_sub_subject",
        ondelete="restrict",
        domain="[('subject_id', '=', subject_id)]",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Part of the subject the enrichment is made for. The main teacher of "
        "that part gives the enrichment. Leave empty when the subject is not "
        "split.",
    )
    homeroom_teacher_id = fields.Many2one(
        string="Homeroom Teacher",
        comodel_name="school_teacher",
        related="homeroom_id.teacher_id",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Homeroom teacher of the homeroom of the student.",
    )
    teacher_id = fields.Many2one(
        string="Subject Teacher",
        comodel_name="school_teacher",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Teacher who gives the enrichment. It is filled with the "
        "main teacher of the subject in the homeroom, taken from the "
        "teaching assignment of the term, and can be changed in "
        "draft.",
    )
    initial_score = fields.Float(
        string="Initial Score",
        readonly=True,
        help="Final score of the report card line when the enrichment "
        "was made. It is copied once and never rewritten.",
    )
    challenge = fields.Text(
        string="Challenge",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Additional challenge given to the student. It can be empty "
        "while the enrichment is a draft, and must be filled before the "
        "enrichment is confirmed.",
    )
    date_deadline = fields.Date(
        string="Deadline",
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="Date the enrichment should be finished.",
    )
    result_note = fields.Text(
        string="Result Note",
        readonly=True,
        states={"open": [("readonly", False)]},
        help="Note of what the student achieved in the challenge. It "
        "is filled while the enrichment is on progress and is required "
        "to finish it. It does not change any score.",
    )

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super(SchoolEnrichment, self)._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "restart_approval_ok",
            "open_ok",
            "done_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @ssi_decorator.pre_confirm_check()
    def _10_check_challenge(self):
        """Require the challenge before the enrichment is confirmed.

        Pre-confirm check: a draft made without a challenge, such as one
        made from the report cards, cannot be confirmed until the
        challenge is filled.

        :raises UserError: when the challenge is empty.
        """
        self.ensure_one()
        if not self.challenge:
            error_message = (
                _(
                    """
Context: Confirm enrichment
Database ID: %s
Problem: The challenge is empty
Solution: Fill the challenge in the Enrichment tab, then confirm the enrichment again
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @ssi_decorator.pre_done_check()
    def _10_check_result_note(self):
        """Require the result note before the enrichment is finished.

        Pre-done check: an enrichment cannot be finished until the
        result note is filled.

        :raises UserError: when the result note is empty.
        """
        self.ensure_one()
        if not self.result_note:
            error_message = (
                _(
                    """
Context: Finish enrichment
Database ID: %s
Problem: The result note is empty
Solution: Fill the result note, then finish the enrichment again
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @api.model
    def _get_main_teacher(self, line):
        """Return the main teacher of the subject of the student.

        When the student takes the subject in a subject class group that
        has a main teacher, that teacher is returned. Otherwise the
        teacher is taken from the running teaching assignment line with
        the main role of the same homeroom, subject and academic term as
        the report card line.

        :param line: a ``school_report_card_line`` record
        :return: a ``school_teacher`` record, empty when no main
            teaching assignment line is found
        """
        teacher = line._get_study_group_main_teacher()
        if teacher:
            return teacher
        assignment_line = (
            self.env["school_teaching_assignment_line"]
            .sudo()
            .search(
                [
                    ("homeroom_id", "=", line.homeroom_id.id),
                    ("subject_id", "=", line.subject_id.id),
                    ("academic_term_id", "=", line.academic_term_id.id),
                    ("role", "=", "main"),
                    ("ended", "=", False),
                ],
                limit=1,
            )
        )
        return assignment_line.teacher_id

    @api.model
    def _prepare_frozen_values(self, line):
        """Return the values copied once from the report card line.

        Extension point: the initial score is a frozen copy, not a
        related field, so a score recomputed on the report card later
        does not change the enrichment.

        :param line: a ``school_report_card_line`` record
        :return: dict with ``initial_score``
        """
        return {"initial_score": line.final_score}

    @api.model_create_multi
    def create(self, vals_list):
        """Create the enrichments and freeze the score of their lines.

        The initial score is always copied from the report card line.
        When no teacher is given, the teacher is filled with the main
        teacher of the sub subject, if one is given, otherwise with the
        main teacher of the subject.

        :param list vals_list: values of the enrichments to create.
        :return: the created enrichments
        """
        for vals in vals_list:
            if not vals.get("report_card_line_id"):
                continue
            line = (
                self.env["school_report_card_line"]
                .sudo()
                .browse(vals["report_card_line_id"])
            )
            vals.update(self._prepare_frozen_values(line))
            if vals.get("sub_subject_id") and not vals.get("teacher_id"):
                sub_subject = (
                    self.env["school_sub_subject"].sudo().browse(vals["sub_subject_id"])
                )
                teacher = line._get_sub_subject_main_teacher(sub_subject)
                if teacher:
                    vals["teacher_id"] = teacher.id
            if not vals.get("teacher_id"):
                teacher = self._get_main_teacher(line)
                if teacher:
                    vals["teacher_id"] = teacher.id
        return super().create(vals_list)

    def write(self, vals):
        """Write the enrichments and refreeze the score on a new line.

        When the report card line is changed in draft, the initial
        score is copied again from the new line.

        :param dict vals: values to write.
        :return: True
        :rtype: bool
        """
        if vals.get("report_card_line_id"):
            line = (
                self.env["school_report_card_line"]
                .sudo()
                .browse(vals["report_card_line_id"])
            )
            vals = dict(vals, **self._prepare_frozen_values(line))
        return super().write(vals)

    @api.onchange("report_card_line_id")
    def onchange_report_card_line_id(self):
        """Show the frozen score and the teacher of the chosen line.

        The values are only a preview: the create method copies them
        again from the report card line.
        """
        self.initial_score = 0.0
        self.teacher_id = False
        if self.report_card_line_id:
            line = self.report_card_line_id.sudo()
            self.initial_score = line.final_score
            self.teacher_id = self._get_main_teacher(line)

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
Context: Save enrichment
Database ID: %s
Problem: The sub subject %s does not belong to the subject of the report card line.
Solution: Choose a sub subject of the subject, or leave the sub subject empty
"""
                    )
                    % (record.id, record.sub_subject_id.display_name)
                )
                raise ValidationError(error_message)

    @api.constrains(
        "report_card_line_id",
        "student_id",
        "subject_id",
        "sub_subject_id",
        "academic_term_id",
        "state",
    )
    def _check_unique_active_enrichment(self):
        """Check that a student has one active enrichment per sub subject.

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
Context: Save enrichment
Database ID: %s
Problem: This student already has an active enrichment for this subject in this term
Solution: Open the existing enrichment or cancel it before making a new one
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
