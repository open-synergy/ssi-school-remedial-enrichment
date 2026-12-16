# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator

SESSION_TYPES = [
    ("remedial", "Remedial"),
    ("enrichment", "Enrichment"),
]


class SchoolRemedialEnrichmentSession(models.Model):
    """Represents one remedial or enrichment meeting of a subject.

    A remedial or an enrichment is carried out in meetings that are
    attended by several students at once. A session is one meeting of
    one subject in one academic term, led by a subject teacher. It is
    a transaction document: it is made in draft, filled with the
    participants taken from the running remedials or enrichments of
    the subject, confirmed, approved by the validator and thereby
    finished, or cancelled. The attendance of each participant is
    recorded as present, sick, excused or absent. A session never
    changes the remedial, the enrichment or any score.
    """

    _name = "school_remedial_enrichment_session"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_confirm",
    ]
    _description = "School Remedial and Enrichment Session"
    _order = "date desc, time_start, id desc"

    # Multiple approval attribute
    _approval_from_state = "draft"
    _approval_to_state = "done"
    _approval_state = "confirm"
    _after_approved_method = "action_done"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_done_policy_fields = False
    _automatically_insert_done_button = False
    _automatically_insert_multiple_approval_page = True

    # Attributes related to add element on form view automatically
    _statusbar_visible_label = "draft,confirm,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "done"

    # Redeclare the state selection so that the translation entries of
    # the state values belong to this module. The values and labels are
    # identical with the mixins, only the module is recorded.
    state = fields.Selection(
        selection_add=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("reject", "Rejected"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        ondelete={
            "confirm": "set default",
            "reject": "set default",
            "done": "set default",
            "cancel": "set default",
        },
    )

    @api.model
    def _default_teacher_id(self):
        """Return the teacher of the current user, when there is one.

        :return: the ``school_teacher`` of the employee of the user
        """
        return self.env.user.employee_id.teacher_id

    company_id = fields.Many2one(
        string="Company",
        comodel_name="res.company",
        required=True,
        default=lambda self: self.env.company,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Company the session belongs to.",
    )
    session_type = fields.Selection(
        string="Type",
        selection=SESSION_TYPES,
        required=True,
        default="remedial",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Kind of documents whose students attend the session. "
        "Remedial sessions take the participants from the running "
        "remedials, enrichment sessions from the running enrichments.",
    )
    academic_term_id = fields.Many2one(
        string="Academic Term",
        comodel_name="school_academic_term",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Academic term the session belongs to.",
    )
    subject_id = fields.Many2one(
        string="Subject",
        comodel_name="school_subject",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Subject taught in the session.",
    )
    teacher_id = fields.Many2one(
        string="Subject Teacher",
        comodel_name="school_teacher",
        required=True,
        ondelete="restrict",
        default=lambda self: self._default_teacher_id(),
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Teacher who leads the session. It is filled with the "
        "teacher of the current user and can be changed in draft.",
    )
    date = fields.Date(
        string="Date",
        required=True,
        default=fields.Date.context_today,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Date the session takes place.",
    )
    time_start = fields.Float(
        string="Start Time",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Time the session starts, in hours.",
    )
    time_end = fields.Float(
        string="End Time",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Time the session ends, in hours. It must be later than "
        "the start time.",
    )
    location = fields.Char(
        string="Location",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Place the session takes place.",
    )
    material = fields.Text(
        string="Material",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Material that is taught in the session.",
    )
    attendance_ids = fields.One2many(
        string="Attendances",
        comodel_name="school_remedial_enrichment_session_attendance",
        inverse_name="session_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Attendance of each participant of the session.",
    )
    attendee_count = fields.Integer(
        string="Attendee Count",
        compute="_compute_attendee_count",
        compute_sudo=True,
        store=True,
        help="Number of participants who were present in the session.",
    )

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super(SchoolRemedialEnrichmentSession, self)._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "restart_approval_ok",
            "done_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @api.depends("attendance_ids.attendance_state")
    def _compute_attendee_count(self):
        """Count the attendances whose participant was present."""
        for record in self:
            result = len(
                record.attendance_ids.filtered(
                    lambda line: line.attendance_state == "present"
                )
            )
            record.attendee_count = result

    @api.model
    def _get_participant_model(self, session_type):
        """Return the model whose documents fill a session type.

        :param str session_type: ``remedial`` or ``enrichment``
        :return: name of the document model
        :rtype: str
        """
        result = "school_remedial"
        if session_type == "enrichment":
            result = "school_enrichment"
        return result

    def _get_participant_criteria(self):
        """Return the domain of the documents that can be participants.

        Extension point: a document is a participant when it is on
        progress and has the subject and the academic term of the
        session.

        :return: search domain on the document model
        :rtype: list
        """
        self.ensure_one()
        return [
            ("state", "=", "open"),
            ("subject_id", "=", self.subject_id.id),
            ("academic_term_id", "=", self.academic_term_id.id),
        ]

    def action_fill_participants(self):
        """Fill the attendance with the running documents of the subject.

        One present attendance is created for each remedial or
        enrichment, according to the session type, that is on progress
        and has the subject and the academic term of the session and is
        not yet in the session.
        """
        for record in self.filtered(lambda r: r.state == "draft"):
            record._fill_participants()

    def _fill_participants(self):
        """Create the attendances of the missing participants.

        :raises UserError: when the subject or the academic term is
            empty.
        """
        self.ensure_one()
        if not self.subject_id or not self.academic_term_id:
            error_message = (
                _(
                    """
Context: Fill participants of remedial and enrichment session
Database ID: %s
Problem: The subject or the academic term is empty
Solution: Fill the subject and the academic term, then fill the participants again
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)
        field_name = "%s_id" % self.session_type
        model = self._get_participant_model(self.session_type)
        existing = self.attendance_ids.mapped(field_name)
        documents = self.env[model].search(self._get_participant_criteria())
        attendance_obj = self.env["school_remedial_enrichment_session_attendance"]
        for document in documents - existing:
            attendance_obj.create(
                {
                    "session_id": self.id,
                    field_name: document.id,
                    "attendance_state": "present",
                }
            )

    @ssi_decorator.pre_confirm_check()
    def _10_check_attendance(self):
        """Require at least one attendance before the session is confirmed.

        :raises UserError: when the session has no attendance line.
        """
        self.ensure_one()
        if not self.attendance_ids:
            error_message = (
                _(
                    """
Context: Confirm remedial and enrichment session
Database ID: %s
Problem: The session has no attendance line
Solution: Fill the participants or add an attendance line, then confirm again
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @api.constrains("time_start", "time_end")
    def _check_time_start_end(self):
        """Check that the session ends after it starts.

        :raises ValidationError: when the end time is not later than
            the start time.
        """
        for record in self:
            if record.time_end <= record.time_start:
                error_message = (
                    _(
                        """
Context: Save remedial and enrichment session
Database ID: %s
Problem: The end time is not later than the start time
Solution: Set an end time that is later than the start time
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
