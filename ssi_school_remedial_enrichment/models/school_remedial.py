# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator

FINAL_SCORE_RULES = [
    ("cap_minimum", "Capped at Minimum Score"),
    ("highest", "Highest Attempt"),
    ("last", "Last Attempt"),
]

REMEDIAL_METHODS = [
    ("relearning", "Relearning"),
    ("individual_guidance", "Individual Guidance"),
    ("group_guidance", "Group Guidance"),
    ("peer_tutoring", "Peer Tutoring"),
    ("assignment", "Assignment"),
    ("retest", "Retest"),
]


class SchoolRemedial(models.Model):
    """Represents the remedial of one student for one subject.

    A remedial is a transaction document made by the subject teacher
    from one scored line of a report card whose score is below the
    minimum score (KKM). It is made in draft, confirmed, approved by
    the curriculum validator and thereby opened, and then finished or
    cancelled. While it is open the teacher records the attempts of
    the student, up to the maximum number of attempts set on the
    company. The initial score and the minimum score are copied from
    the report card line when the remedial is created and never
    change; the final score is computed from the attempts by the rule
    set on the company, and the result is passed when the final score
    reaches the minimum score. The score of the report card line is
    never written. Only one active remedial may exist for the same
    student, subject, sub subject and academic term.
    """

    _name = "school_remedial"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_open",
        "mixin.transaction_confirm",
    ]
    _description = "School Remedial"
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
        help="Company the remedial belongs to. Its settings decide the "
        "final score rule and the maximum number of attempts.",
    )
    date = fields.Date(
        string="Date",
        required=True,
        default=fields.Date.context_today,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Date the remedial is made.",
    )
    report_card_line_id = fields.Many2one(
        string="Report Card Line",
        comodel_name="school_report_card_line",
        required=True,
        ondelete="restrict",
        domain="[('is_scored', '=', True), " "('report_card_state', '!=', 'cancel')]",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Scored line of the report card the remedial is made for. "
        "The student, homeroom, academic term, subject, initial score "
        "and minimum score are taken from it.",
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
        help="Part of the subject the remedial is made for. The main teacher of "
        "that part gives the remedial. Leave empty when the subject is not "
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
        help="Teacher who gives the remedial. It is filled with the "
        "main teacher of the subject in the homeroom, taken from the "
        "teaching assignment of the term, and can be changed in "
        "draft.",
    )
    initial_score = fields.Float(
        string="Initial Score",
        readonly=True,
        help="Final score of the report card line when the remedial "
        "was made. It is copied once and never rewritten.",
    )
    minimum_score = fields.Float(
        string="Minimum Score",
        readonly=True,
        help="Minimum score (KKM) of the report card line when the "
        "remedial was made. It is copied once and never rewritten.",
    )
    objective_ids = fields.Many2many(
        string="Learning Objectives",
        comodel_name="school_subject_outcome_objective",
        relation="rel_school_remedial_2_objective",
        column1="remedial_id",
        column2="objective_id",
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="Learning objectives of the subject the remedial works on.",
    )
    remedial_method = fields.Selection(
        string="Remedial Method",
        selection=REMEDIAL_METHODS,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Planned way of giving the remedial.",
    )
    date_deadline = fields.Date(
        string="Deadline",
        readonly=True,
        states={"draft": [("readonly", False)], "open": [("readonly", False)]},
        help="Date the remedial should be finished.",
    )
    attempt_ids = fields.One2many(
        string="Attempts",
        comodel_name="school_remedial_attempt",
        inverse_name="remedial_id",
        readonly=True,
        states={"open": [("readonly", False)]},
        help="Attempts the student made. Attempts can only be recorded "
        "while the remedial is open, up to the maximum number of "
        "attempts set on the company.",
    )
    final_score = fields.Float(
        string="Final Score",
        compute="_compute_final_score",
        store=True,
        compute_sudo=True,
        group_operator="avg",
        help="Final score decided by the final score rule of the "
        "company from the initial score and the attempts. It does not "
        "change any more once the remedial is Done, even if the rule of "
        "the company changes later. It is only shown here; the score of "
        "the report card is not changed.",
    )
    result = fields.Selection(
        string="Result",
        selection=[
            ("passed", "Passed"),
            ("not_passed", "Not Passed"),
        ],
        compute="_compute_result",
        store=True,
        compute_sudo=True,
        help="Passed when the final score reaches the minimum score.",
    )
    follow_up_note = fields.Text(
        string="Follow-up Note",
        help="Follow-up the school will take. It is required to finish "
        "a remedial that is not passed.",
    )

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super(SchoolRemedial, self)._get_policy_field()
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

    @ssi_decorator.pre_done_check()
    def _10_check_follow_up_note(self):
        """Require a follow-up note when the result is not passed.

        Pre-done check: a remedial whose result is not passed cannot
        be finished until the follow-up note is filled.

        :raises UserError: when the result is not passed and the
            follow-up note is empty.
        """
        self.ensure_one()
        if self.result == "not_passed" and not self.follow_up_note:
            error_message = (
                _(
                    """
Context: Finish remedial
Database ID: %s
Problem: The result is not passed and the follow-up note is empty
Solution: Fill the follow-up note, then finish the remedial again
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

        Extension point: the initial score and the minimum score are
        frozen copies, not related fields, so a score recomputed on
        the report card later does not change the remedial.

        :param line: a ``school_report_card_line`` record
        :return: dict with ``initial_score`` and ``minimum_score``
        """
        return {
            "initial_score": line.final_score,
            "minimum_score": line.minimum_score,
        }

    @api.model_create_multi
    def create(self, vals_list):
        """Create the remedials and freeze the scores of their lines.

        The initial score and the minimum score are always copied from
        the report card line. When no teacher is given, the teacher is
        filled with the main teacher of the sub subject, if one is
        given, otherwise with the main teacher of the subject.

        :param list vals_list: values of the remedials to create.
        :return: the created remedials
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
        """Write the remedials and refreeze the scores on a new line.

        When the report card line is changed in draft, the initial
        score and the minimum score are copied again from the new
        line.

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
        """Show the frozen scores and the teacher of the chosen line.

        The values are only a preview: the create method copies them
        again from the report card line.
        """
        self.initial_score = 0.0
        self.minimum_score = 0.0
        self.teacher_id = False
        self.objective_ids = False
        if self.report_card_line_id:
            line = self.report_card_line_id.sudo()
            self.initial_score = line.final_score
            self.minimum_score = line.minimum_score
            self.teacher_id = self._get_main_teacher(line)

    @api.depends(
        "state",
        "initial_score",
        "minimum_score",
        "company_id.remedial_final_score_rule",
        "attempt_ids.score",
        "attempt_ids.date",
    )
    def _compute_final_score(self):
        """Compute the final score from the attempts by the company rule.

        Without any attempt the final score is the initial score. With
        attempts the rule of the company decides: ``cap_minimum`` takes
        the highest attempt but not above the minimum score and never
        below the initial score, ``highest`` takes the highest attempt
        but never below the initial score, and ``last`` takes the score
        of the last attempt.

        The final score is frozen once the remedial is ``done``: the
        stored value is kept, so a later change of the company rule or
        of the attempts does not alter it. Leaving ``done`` (cancel and
        restart) computes it again by the rule of that time. The
        ``pre_done_check`` hook reads ``result`` before the state is
        written, so a pending recompute finishes before the freeze.
        """
        for record in self:
            result = record.final_score
            if record.state != "done":
                result = record.initial_score
                scores = record.attempt_ids.mapped("score")
                if scores:
                    rule = record.company_id.remedial_final_score_rule
                    highest = max(scores)
                    if rule == "highest":
                        result = max(record.initial_score, highest)
                    elif rule == "last":
                        result = record.attempt_ids[-1].score
                    else:
                        result = max(
                            record.initial_score,
                            min(highest, record.minimum_score),
                        )
            record.final_score = result

    @api.depends("final_score", "minimum_score")
    def _compute_result(self):
        """Compute the result: passed when the final score is enough."""
        for record in self:
            result = "not_passed"
            if record.final_score >= record.minimum_score:
                result = "passed"
            record.result = result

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
