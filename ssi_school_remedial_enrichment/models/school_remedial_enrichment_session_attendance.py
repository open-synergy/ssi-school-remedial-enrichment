# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SchoolRemedialEnrichmentSessionAttendance(models.Model):
    """Represents the attendance of one participant at a session.

    An attendance line points to the remedial or the enrichment of one
    student and records whether the student was present, sick, excused
    or absent. A line follows the type of its session: remedial
    sessions take remedials and enrichment sessions take enrichments,
    both of the same subject and academic term as the session. A
    document can only be added once to a session, and only while it is
    on progress.
    """

    _name = "school_remedial_enrichment_session_attendance"
    _description = "School Remedial and Enrichment Session Attendance"
    _order = "session_id, id"

    session_id = fields.Many2one(
        string="# Session",
        comodel_name="school_remedial_enrichment_session",
        required=True,
        ondelete="cascade",
        help="Session this attendance belongs to.",
    )
    session_type = fields.Selection(
        string="Session Type",
        related="session_id.session_type",
        store=True,
        compute_sudo=True,
        readonly=True,
        help="Type of the session of the attendance.",
    )
    remedial_id = fields.Many2one(
        string="Remedial",
        comodel_name="school_remedial",
        ondelete="restrict",
        help="Remedial of the participant, for a remedial session.",
    )
    enrichment_id = fields.Many2one(
        string="Enrichment",
        comodel_name="school_enrichment",
        ondelete="restrict",
        help="Enrichment of the participant, for an enrichment session.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        compute="_compute_student_id",
        compute_sudo=True,
        store=True,
        help="Student of the remedial or the enrichment.",
    )
    attendance_state = fields.Selection(
        string="Attendance",
        selection=[
            ("present", "Present"),
            ("sick", "Sick"),
            ("excused", "Excused"),
            ("absent", "Absent"),
        ],
        required=True,
        default="present",
        help="Whether the student was present, sick, excused or absent.",
    )
    note = fields.Char(
        string="Note",
        help="Short note about the attendance.",
    )

    @api.depends("remedial_id.student_id", "enrichment_id.student_id")
    def _compute_student_id(self):
        """Compute the student from the remedial or the enrichment."""
        for record in self:
            result = record.remedial_id.student_id or record.enrichment_id.student_id
            record.student_id = result

    @api.model_create_multi
    def create(self, vals_list):
        """Create the attendances of documents that are on progress.

        :param list vals_list: values of the attendances to create.
        :return: the created attendances
        :raises ValidationError: when the document of an attendance is
            not on progress.
        """
        records = super().create(vals_list)
        for record in records.sudo():
            document = record.remedial_id or record.enrichment_id
            if document and document.state != "open":
                error_message = (
                    _(
                        """
Context: Add participant of remedial and enrichment session
Database ID: %s
Problem: Only a document that is on progress can be added to a session
Solution: Approve the document first, or choose another document
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
        return records

    @api.constrains("session_id", "remedial_id", "enrichment_id")
    def _check_document_type(self):
        """Check that the document follows the type of the session.

        :raises ValidationError: when the document is not exactly the
            remedial of a remedial session or the enrichment of an
            enrichment session.
        """
        for record in self.sudo():
            if record.session_type == "remedial":
                wrong = not record.remedial_id or bool(record.enrichment_id)
            else:
                wrong = not record.enrichment_id or bool(record.remedial_id)
            if wrong:
                error_message = (
                    _(
                        """
Context: Save attendance of remedial and enrichment session
Database ID: %s
Problem: The document does not follow the type of the session
Solution: Choose a remedial for a remedial session, or an enrichment for an enrichment session
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("session_id", "remedial_id", "enrichment_id")
    def _check_document_subject_term(self):
        """Check that the document has the subject and term of the session.

        :raises ValidationError: when the subject or the academic term
            of the document differs from the session.
        """
        for record in self.sudo():
            document = record.remedial_id or record.enrichment_id
            session = record.session_id
            if document and (
                document.subject_id != session.subject_id
                or document.academic_term_id != session.academic_term_id
            ):
                error_message = (
                    _(
                        """
Context: Save attendance of remedial and enrichment session
Database ID: %s
Problem: The document has another subject or academic term than the session
Solution: Choose a document of the subject and the academic term of the session
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("session_id", "remedial_id", "enrichment_id")
    def _check_unique_document(self):
        """Check that a document is added once to a session.

        :raises ValidationError: when the same remedial or enrichment
            is already an attendance of the session.
        """
        for record in self.sudo():
            domain = [
                ("id", "!=", record.id),
                ("session_id", "=", record.session_id.id),
            ]
            if record.remedial_id:
                domain.append(("remedial_id", "=", record.remedial_id.id))
            elif record.enrichment_id:
                domain.append(("enrichment_id", "=", record.enrichment_id.id))
            else:
                continue
            if self.search_count(domain):
                error_message = (
                    _(
                        """
Context: Save attendance of remedial and enrichment session
Database ID: %s
Problem: The document is already a participant of this session
Solution: Remove the duplicate line
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
