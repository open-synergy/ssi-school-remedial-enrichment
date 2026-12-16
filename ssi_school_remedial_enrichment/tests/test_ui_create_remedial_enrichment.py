# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged

# Subject label -> final score of its report card line. The minimum
# score of every subject is 70, so Low is under it, Middle is between
# the minimum score and the threshold, and High reaches the threshold
# (the minimum score plus the default margin of 10).
SCORES = {"Low": 60.0, "Middle": 75.0, "High": 95.0}


@tagged("post_install", "-at_install")
class TestUiCreateRemedialEnrichment(HttpSavepointCase):
    """Tour test for the ``create_remedial_enrichment`` wizard."""

    @classmethod
    def _run_transition(cls, record, method):
        """Advance a fixture document through one workflow method.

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
            {"name": "TOUR CRE Grade Type", "code": "/"}
        )
        school = env["school"].create(
            {
                "name": "TOUR CRE School",
                "code": "/",
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "TOUR CRE Year",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = env["school_academic_term"].create(
            {
                "name": "TOUR CRE Term",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = env["school_grade"].create(
            {"name": "TOUR CRE Grade", "code": "/", "type_id": grade_type.id}
        )
        grade_class = env["school_grade_class"].create(
            {
                "name": "TOUR CRE Class",
                "code": "/",
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        component_daily = env["school_score_component"].create(
            {
                "name": "TOUR CRE UH",
                "code": "/",
                "category": "daily_test",
                "sequence": 10,
            }
        )
        component_exam = env["school_score_component"].create(
            {
                "name": "TOUR CRE PTS",
                "code": "/",
                "category": "mid_term_exam",
                "sequence": 40,
            }
        )
        report_type = env["school_report_card_type"].create(
            {
                "name": "TOUR CRE Mid-Term",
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
        partner = env["res.partner"].create({"name": "TOUR CRE Teacher Home"})
        user = env["res.users"].create(
            {"name": "TOUR CRE Teacher User", "login": "tour_cre_teacher"}
        )
        employee = env["hr.employee"].create(
            {
                "name": "TOUR CRE Teacher Employee",
                "company_id": env.ref("base.main_company").id,
                "address_home_id": partner.id,
                "user_id": user.id,
            }
        )
        return env["school_teacher"].create(
            {"name": "TOUR CRE Teacher", "code": "/", "employee_id": employee.id}
        )

    @classmethod
    def _create_student_card(cls, structure, homeroom):
        """Create an open enrollment and the report card of a student.

        :param structure: dict returned by ``_create_structure``
        :param homeroom: the ``school_homeroom`` of the enrollment
        :return: the new ``school_report_card``
        """
        env = cls.env
        contact = env["res.partner"].create({"name": "TOUR CRE Student Contact"})
        student = env["school_student"].create(
            {
                "name": "TOUR CRE Student",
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
    def setUpClass(cls):
        """Create the scored report card lines of the Pre-Condition.

        The report card has one scored line for each label of
        ``SCORES``, and the main teacher of every subject has a teaching
        assignment line for the homeroom. ``base.user_admin`` belongs to
        the validator groups of the remedial and the enrichment, so it
        can run the wizard and see its documents. The company keeps the
        default enrichment threshold, the minimum score plus 10.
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
        for label in SCORES:
            subjects[label] = env["school_subject"].create(
                {
                    "name": "TOUR CRE %s Subject" % label,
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
        for label, subject in subjects.items():
            line = card.line_ids.filtered(lambda r, s=subject: r.subject_id == s)
            line.write({"final_score": SCORES[label], "is_scored": True})

    def test_create_documents(self):
        """Run the create documents tour for the wizard.

        IK: docs/create_remedial_enrichment/01-create-documents.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_create_remedial_enrichment_create_documents",
            login="admin",
        )
