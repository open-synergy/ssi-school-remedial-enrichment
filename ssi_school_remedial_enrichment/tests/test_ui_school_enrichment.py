# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged

LABELS = (
    "Create",
    "Confirm",
    "Approve",
    "Reject",
    "RestartApproval",
    "Done",
    "Cancel",
    "Restart",
)


@tagged("post_install", "-at_install")
class TestUiSchoolEnrichment(HttpSavepointCase):
    """Tour tests for the ``school_enrichment`` work instructions."""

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
            {"name": "TOUR ENR Grade Type", "code": "/"}
        )
        school = env["school"].create(
            {
                "name": "TOUR ENR School",
                "code": "/",
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "TOUR ENR Year",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = env["school_academic_term"].create(
            {
                "name": "TOUR ENR Term",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = env["school_grade"].create(
            {"name": "TOUR ENR Grade", "code": "/", "type_id": grade_type.id}
        )
        grade_class = env["school_grade_class"].create(
            {
                "name": "TOUR ENR Class",
                "code": "/",
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        component_daily = env["school_score_component"].create(
            {
                "name": "TOUR ENR UH",
                "code": "/",
                "category": "daily_test",
                "sequence": 10,
            }
        )
        component_exam = env["school_score_component"].create(
            {
                "name": "TOUR ENR PTS",
                "code": "/",
                "category": "mid_term_exam",
                "sequence": 40,
            }
        )
        report_type = env["school_report_card_type"].create(
            {
                "name": "TOUR ENR Mid-Term",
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
        partner = env["res.partner"].create({"name": "TOUR ENR Teacher Home"})
        user = env["res.users"].create(
            {"name": "TOUR ENR Teacher User", "login": "tour_enr_teacher"}
        )
        employee = env["hr.employee"].create(
            {
                "name": "TOUR ENR Teacher Employee",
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
        card = env["school_report_card"].create(
            {
                "enrollment_id": enrollment.id,
                "type_id": structure["report_type"].id,
                "print_date": "2026-12-20",
                "print_city": "Jakarta",
                "user_id": cls.admin.id,
            }
        )
        return card

    @classmethod
    def _create_enrichment(cls, label):
        """Create the draft enrichment of one tour.

        The enrichment is made for the report card line of the subject of
        the tour, so the row of the list is found by the subject name.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school_enrichment``, in draft
        """
        line = cls.lines[label]
        return (
            cls.env["school_enrichment"]
            .with_user(cls.admin)
            .create(
                {
                    "report_card_line_id": line.id,
                    "challenge": "TOUR challenge",
                    "user_id": cls.admin.id,
                }
            )
        )

    @classmethod
    def setUpClass(cls):
        """Create the report card lines and one enrichment per tour.

        ``base.user_admin`` belongs to the validator group of
        ``school_enrichment``, so it can run every tour below and sees
        every fixture. The report card has one scored line per tour with
        a score of 95 far above the minimum score of 70, and every tour
        works on the enrichment of its own subject.
        """
        super().setUpClass()
        env = cls.env
        cls.admin = env.ref("base.user_admin")
        structure = cls._create_structure()
        teacher = cls._create_teacher()
        homeroom = env["school_homeroom"].create(
            {
                "academic_year_id": structure["year"].id,
                "academic_term_id": structure["term"].id,
                "school_id": structure["school"].id,
                "grade_id": structure["grade"].id,
                "grade_class_id": structure["grade_class"].id,
                "teacher_id": teacher.id,
            }
        )
        subjects = {}
        for label in LABELS:
            subjects[label] = env["school_subject"].create(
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
        assignment = env["school_teaching_assignment"].create(
            {
                "teacher_id": teacher.id,
                "academic_term_id": structure["term"].id,
                "user_id": cls.admin.id,
            }
        )
        for subject in subjects.values():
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
        cls.lines = {}
        for label, subject in subjects.items():
            line = card.line_ids.filtered(lambda r, s=subject: r.subject_id == s)
            line.write({"final_score": 95.0, "is_scored": True})
            cls.lines[label] = line

        # Pre-Condition 01-create.md: a scored line without an enrichment.
        # Pre-Condition 02-confirm.md: Draft.
        cls._create_enrichment("Confirm")

        # Pre-Condition 03-approve.md and 04-reject.md: Waiting for
        # Approval, with ``admin`` among the active approvers.
        approve = cls._create_enrichment("Approve")
        cls._run_transition(approve, "action_confirm")
        reject = cls._create_enrichment("Reject")
        cls._run_transition(reject, "action_confirm")

        # Pre-Condition 05-restart-approval.md: Waiting for Approval,
        # with a stalled approval process. No approval template matches
        # the record, so the Restart Approval Process button is shown.
        stalled = cls._create_enrichment("RestartApproval")
        cls._run_transition(stalled, "action_confirm")
        stalled.write({"approval_template_id": False})

        # Pre-Condition 06-done.md: On Progress with an empty result
        # note, which the tour fills in before it finishes the document.
        done = cls._create_enrichment("Done")
        cls._run_transition(done, "action_confirm")
        cls._run_transition(done, "action_approve_approval")

        # Pre-Condition 07-cancel.md: a global reason exists, and the
        # enrichment is Draft, one of the states the policy allows.
        env["base.cancel_reason"].with_user(cls.admin).create(
            {
                "name": "Tour Enrichment Cancel Reason",
                "code": "TOURENRCR",
                "global_use": True,
            }
        )
        cls._create_enrichment("Cancel")

        # Pre-Condition 08-restart.md: Rejected.
        restart = cls._create_enrichment("Restart")
        cls._run_transition(restart, "action_confirm")
        cls._run_transition(restart, "action_reject_approval")

    def test_create(self):
        """Run the create tour for ``school_enrichment``.

        IK: docs/school_enrichment/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_create",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour for ``school_enrichment``.

        IK: docs/school_enrichment/02-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour for ``school_enrichment``.

        IK: docs/school_enrichment/03-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour for ``school_enrichment``.

        IK: docs/school_enrichment/04-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_reject",
            login="admin",
        )

    def test_restart_approval(self):
        """Run the restart approval tour for ``school_enrichment``.

        IK: docs/school_enrichment/05-restart-approval.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_restart_approval",
            login="admin",
        )

    def test_done(self):
        """Run the done tour for ``school_enrichment``.

        IK: docs/school_enrichment/06-done.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_done",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour for ``school_enrichment``.

        IK: docs/school_enrichment/07-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour for ``school_enrichment``.

        IK: docs/school_enrichment/08-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_school_enrichment_restart",
            login="admin",
        )
