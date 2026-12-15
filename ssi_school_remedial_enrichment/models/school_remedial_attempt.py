# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from .school_remedial import REMEDIAL_METHODS


class SchoolRemedialAttempt(models.Model):
    """Represents one attempt of the student on a remedial.

    An attempt records the date, the method and the score of one try
    of the student. Attempts are recorded by the subject teacher while
    the remedial is open, and their number cannot go over the maximum
    number of attempts set on the company of the remedial.
    """

    _name = "school_remedial_attempt"
    _description = "School Remedial Attempt"
    _order = "date, id"

    remedial_id = fields.Many2one(
        string="# Remedial",
        comodel_name="school_remedial",
        required=True,
        ondelete="cascade",
        help="Remedial this attempt belongs to.",
    )
    date = fields.Date(
        string="Date",
        required=True,
        default=fields.Date.context_today,
        help="Date of the attempt.",
    )
    method = fields.Selection(
        string="Method",
        selection=REMEDIAL_METHODS,
        help="Way the attempt was done.",
    )
    score = fields.Float(
        string="Score",
        required=True,
        help="Score the student earned in the attempt.",
    )
    note = fields.Char(
        string="Note",
        help="Short note about the attempt.",
    )

    @api.constrains("remedial_id", "date", "method", "score", "note")
    def _check_remedial_open(self):
        """Check that the remedial of the attempt is open.

        :raises ValidationError: when the remedial is not on progress.
        """
        for record in self.sudo():
            if record.remedial_id.state != "open":
                error_message = (
                    _(
                        """
Context: Save remedial attempt
Database ID: %s
Problem: Attempts can only be recorded while the remedial is on progress
Solution: Approve the remedial first, or restart it
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("remedial_id")
    def _check_max_attempt(self):
        """Check that the attempts do not exceed the company maximum.

        A maximum of zero on the company means no limit.

        :raises ValidationError: when the remedial has more attempts
            than the maximum number of attempts of its company.
        """
        for record in self.sudo():
            remedial = record.remedial_id
            maximum = remedial.company_id.remedial_max_attempt
            if maximum > 0 and len(remedial.attempt_ids) > maximum:
                error_message = (
                    _(
                        """
Context: Save remedial attempt
Database ID: %s
Problem: The remedial has more attempts than the maximum of %s
Solution: Remove an attempt or raise the maximum in the Settings
"""
                    )
                    % (record.id, maximum)
                )
                raise ValidationError(error_message)

    def unlink(self):
        """Delete the attempts, only while their remedial is open.

        An attempt of a finished or cancelled remedial is part of the
        history of the final score, so it cannot be removed.

        :return: True
        :rtype: bool
        :raises ValidationError: when the remedial of an attempt is not
            on progress.
        """
        for record in self.sudo():
            if record.remedial_id.state != "open":
                error_message = (
                    _(
                        """
Context: Delete remedial attempt
Database ID: %s
Problem: Attempts can only be removed while the remedial is on progress
Solution: Restart the remedial to change its attempts
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
        return super().unlink()
