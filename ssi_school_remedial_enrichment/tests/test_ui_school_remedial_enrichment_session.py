# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged

LABELS = (
    "Create",
    "Fill",
    "Attendance",
    "Confirm",
    "Approve",
    "Reject",
    "RestartApproval",
    "Cancel",
    "Restart",
)

#: Labels whose session is filled with the participant of its subject.
FILLED_LABELS = ("Confirm", "Approve", "Reject", "RestartApproval", "Restart")

#: Labels whose subject has a remedial on progress.
REMEDIAL_LABELS = ("Fill", "Attendance") + FILLED_LABELS


@tagged("post_install", "-at_install")
class TestUiSchoolRemedialEnrichmentSession(HttpSavepointCase):
    """Tour tests for the ``school_remedial_enrichment_session`` work instructions."""

    @classmethod
    def _run_transition(cls, record, method):
        """Advance a fixture document through one workflow method.

        The policy fields guarding each button are computed from
        ``policy.template`` against the state written by the previous
        transition, so the cache is dropped before every call.

        :param record: the document to advance
        :param method: name of the workflow method, e.g.
            ``"action_confirm"``
        """
        record.invalidate_cache()
        getattr(record.with_user(cls.admin), method)()
        record.invalidate_cache()

    @classmethod
    def _create_structure(cls):
        """Create the school, term, grade, class and report card type.

        :return: dict of the created records
        """
        env = cls.env
        grade_type = env["school_grade_type"].create(
            {"name": "TOUR SES Grade Type", "code": "/"}
        )
        school = env["school"].create(
            {
                "name": "TOUR SES School",
                "code": "/",
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "TOUR SES Year",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = env["school_academic_term"].create(
            {
                "name": "TOUR SES Term",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = env["school_grade"].create(
            {"name": "TOUR SES Grade", "code": "/", "type_id": grade_type.id}
        )
        grade_class = env["school_grade_class"].create(
            {
                "name": "TOUR SES Class",
                "code": "/",
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        component_daily = env["school_score_component"].create(
            {
                "name": "TOUR SES UH",
                "code": "/",
                "category": "daily_test",
                "sequence": 10,
            }
        )
        component_exam = env["school_score_component"].create(
            {
                "name": "TOUR SES PTS",
                "code": "/",
                "category": "mid_term_exam",
                "sequence": 40,
            }
        )
        report_type = env["school_report_card_type"].create(
            {
                "name": "TOUR SES Mid-Term",
                "code": "/",
                "term_type": "mid_term",
                "average_weight": 70.0,
                "average_component_ids": [(6, 0, [component_daily.id])],
                "weight_ids": [
                    (0, 0, {"component_id": component_exam.id, "weight": 30.0})
                ],
            }
        )
        return {
            "school": school,
            "year": year,
            "term": term,
            "grade": grade,
            "grade_class": grade_class,
            "report_type": report_type,
        }

    @classmethod
    def _create_teacher(cls):
        """Create the teacher of every subject, with an employee and a user.

        :return: the new ``school_teacher``
        """
        env = cls.env
        partner = env["res.partner"].create({"name": "TOUR SES Teacher Home"})
        user = env["res.users"].create(
            {"name": "TOUR SES Teacher User", "login": "tour_ses_teacher"}
        )
        employee = env["hr.employee"].create(
            {
                "name": "TOUR SES Teacher Employee",
                "company_id": env.ref("base.main_company").id,
                "address_home_id": partner.id,
                "user_id": user.id,
            }
        )
        return env["school_teacher"].create(
            {"name": "TOUR Teacher", "code": "/", "employee_id": employee.id}
        )

    @classmethod
    def _create_student_card(cls, structure, homeroom):
        """Create an open enrollment and the report card of a student.

        :param structure: dict returned by ``_create_structure``
        :param homeroom: the ``school_homeroom`` of the enrollment
        :return: the new ``school_report_card``
        """
        env = cls.env
        contact = env["res.partner"].create({"name": "TOUR Student Contact"})
        student = env["school_student"].create(
            {
                "name": "TOUR Student",
                "code": "/",
                "contact_id": contact.id,
                "school_id": structure["school"].id,
            }
        )
        enrollment = env["school_enrollment"].create(
            {
                "academic_year_id": structure["year"].id,
                "academic_term_id": structure["term"].id,
                "school_id": structure["school"].id,
                "grade_id": structure["grade"].id,
                "grade_class_id": structure["grade_class"].id,
                "homeroom_id": homeroom.id,
                "student_id": student.id,
                "currency_id": env.company.currency_id.id,
            }
        )
        cls._run_transition(enrollment, "action_confirm")
        cls._run_transition(enrollment, "action_approve_approval")
        return env["school_report_card"].create(
            {
                "enrollment_id": enrollment.id,
                "type_id": structure["report_type"].id,
                "print_date": "2026-12-20",
                "print_city": "Jakarta",
                "user_id": cls.admin.id,
            }
        )

    @classmethod
    def _create_session(cls, label):
        """Create the draft session of one tour.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school_remedial_enrichment_session``, in draft
        """
        return (
            cls.env["school_remedial_enrichment_session"]
            .with_user(cls.admin)
            .create(
                {
                    "session_type": "remedial",
                    "academic_term_id": cls.term.id,
                    "subject_id": cls.subjects[label].id,
                    "teacher_id": cls.teacher.id,
                    "date": "2026-12-10",
                    "time_start": 8.0,
                    "time_end": 9.5,
                    "user_id": cls.admin.id,
                }
            )
        )

    @classmethod
    def _create_subjects(cls, structure):
        """Create one subject per tour, taught in the grade.

        :param structure: dict returned by ``_create_structure``
        :return: dict of the subjects by label
        """
        subjects = {}
        for label in LABELS:
            subjects[label] = cls.env["school_subject"].create(
                {
                    "name": "TOUR %s Subject" % label,
                    "code": "/",
                    "grade_ids": [(6, 0, [structure["grade"].id])],
                    "minimum_score_ids": [
                        (
                            0,
                            0,
                            {
                                "grade_id": structure["grade"].id,
                                "minimum_score": 70.0,
                            },
                        )
                    ],
                }
            )
        return subjects

    @classmethod
    def _create_remedials(cls, structure, homeroom):
        """Create a remedial on progress for each subject that needs one.

        The report card has one scored line per subject with a score of
        60 under the minimum score of 70. Every remedial is confirmed
        and approved, so its state is On Progress.

        :param structure: dict returned by ``_create_structure``
        :param homeroom: the ``school_homeroom`` of the student
        """
        env = cls.env
        assignment = env["school_teaching_assignment"].create(
            {
                "teacher_id": cls.teacher.id,
                "academic_term_id": structure["term"].id,
                "user_id": cls.admin.id,
            }
        )
        for subject in cls.subjects.values():
            env["school_teaching_assignment_line"].create(
                {
                    "assignment_id": assignment.id,
                    "homeroom_id": homeroom.id,
                    "subject_id": subject.id,
                    "role": "main",
                    "weekly_hours": 2,
                }
            )
        card = cls._create_student_card(structure, homeroom)
        card.with_user(cls.admin).action_generate_lines()
        for label in REMEDIAL_LABELS:
            subject = cls.subjects[label]
            line = card.line_ids.filtered(lambda r, s=subject: r.subject_id == s)
            line.write({"final_score": 60.0, "is_scored": True})
            remedial = (
                env["school_remedial"]
                .with_user(cls.admin)
                .create({"report_card_line_id": line.id, "user_id": cls.admin.id})
            )
            cls._run_transition(remedial, "action_confirm")
            cls._run_transition(remedial, "action_approve_approval")

    @classmethod
    def setUpClass(cls):
        """Create the remedials on progress and one session per tour.

        ``base.user_admin`` belongs to the validator group of
        ``school_remedial_enrichment_session``, so it can run every tour
        below and sees every fixture. Every tour works on the session of
        its own subject.
        """
        super().setUpClass()
        env = cls.env
        cls.admin = env.ref("base.user_admin")
        structure = cls._create_structure()
        cls.term = structure["term"]
        cls.teacher = cls._create_teacher()
        homeroom = env["school_homeroom"].create(
            {
                "academic_year_id": structure["year"].id,
                "academic_term_id": structure["term"].id,
                "school_id": structure["school"].id,
                "grade_id": structure["grade"].id,
                "grade_class_id": structure["grade_class"].id,
                "teacher_id": cls.teacher.id,
            }
        )
        cls.subjects = cls._create_subjects(structure)
        cls._create_remedials(structure, homeroom)

        # Pre-Condition 01-create.md: the subject exists and no session
        # is made for it yet.
        # Pre-Condition 02-fill-participants.md and 03-record-attendance.md:
        # Draft without any attendance line, and a remedial on progress.
        cls._create_session("Fill")
        cls._create_session("Attendance")

        # Pre-Condition 04-confirm.md: Draft with an attendance line.
        cls._create_session("Confirm").action_fill_participants()

        # Pre-Condition 05-approve.md and 06-reject.md: Waiting for
        # Approval, with ``admin`` among the active approvers.
        for label in ("Approve", "Reject"):
            session = cls._create_session(label)
            session.action_fill_participants()
            cls._run_transition(session, "action_confirm")

        # Pre-Condition 07-restart-approval.md: Waiting for Approval,
        # with a stalled approval process. No approval template matches
        # the record, so the Restart Approval Process button is shown.
        stalled = cls._create_session("RestartApproval")
        stalled.action_fill_participants()
        cls._run_transition(stalled, "action_confirm")
        stalled.write({"approval_template_id": False})

        # Pre-Condition 08-cancel.md: a global reason exists, and the
        # session is Draft, one of the states the policy allows.
        env["base.cancel_reason"].with_user(cls.admin).create(
            {
                "name": "Tour Session Cancel Reason",
                "code": "TOURSESCR",
                "global_use": True,
            }
        )
        cls._create_session("Cancel")

        # Pre-Condition 09-restart.md: Rejected.
        restart = cls._create_session("Restart")
        restart.action_fill_participants()
        cls._run_transition(restart, "action_confirm")
        cls._run_transition(restart, "action_reject_approval")

    def _start(self, name):
        """Start one tour of the session as the administrator.

        :param name: tour suffix, e.g. ``"create"``
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_" + name,
            login="admin",
        )

    def test_create(self):
        """Run the create tour for ``school_remedial_enrichment_session``.

        IK: docs/school_remedial_enrichment_session/01-create.md
        """
        self._start("create")

    def test_fill_participants(self):
        """Run the fill participants tour for the session.

        IK: docs/school_remedial_enrichment_session/02-fill-participants.md
        """
        self._start("fill_participants")

    def test_record_attendance(self):
        """Run the record attendance tour for the session.

        IK: docs/school_remedial_enrichment_session/03-record-attendance.md
        """
        self._start("record_attendance")

    def test_confirm(self):
        """Run the confirm tour for the session.

        IK: docs/school_remedial_enrichment_session/04-confirm.md
        """
        self._start("confirm")

    def test_approve(self):
        """Run the approve tour for the session.

        IK: docs/school_remedial_enrichment_session/05-approve.md
        """
        self._start("approve")

    def test_reject(self):
        """Run the reject tour for the session.

        IK: docs/school_remedial_enrichment_session/06-reject.md
        """
        self._start("reject")

    def test_restart_approval(self):
        """Run the restart approval tour for the session.

        IK: docs/school_remedial_enrichment_session/07-restart-approval.md
        """
        self._start("restart_approval")

    def test_cancel(self):
        """Run the cancel tour for the session.

        IK: docs/school_remedial_enrichment_session/08-cancel.md
        """
        self._start("cancel")

    def test_restart(self):
        """Run the restart tour for the session.

        IK: docs/school_remedial_enrichment_session/09-restart.md
        """
        self._start("restart")
