# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCreateRemedialEnrichmentSubSubject(HttpSavepointCase):
    """Tour test for the wizard with a split subject."""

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
            {"name": "TOUR SUB Grade Type", "code": "/"}
        )
        school = env["school"].create(
            {
                "name": "TOUR SUB School",
                "code": "/",
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "TOUR SUB Year",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = env["school_academic_term"].create(
            {
                "name": "TOUR SUB Term",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = env["school_grade"].create(
            {"name": "TOUR SUB Grade", "code": "/", "type_id": grade_type.id}
        )
        grade_class = env["school_grade_class"].create(
            {
                "name": "TOUR SUB Class",
                "code": "/",
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        component_daily = env["school_score_component"].create(
            {
                "name": "TOUR SUB UH",
                "code": "/",
                "category": "daily_test",
                "sequence": 10,
            }
        )
        component_exam = env["school_score_component"].create(
            {
                "name": "TOUR SUB PTS",
                "code": "/",
                "category": "mid_term_exam",
                "sequence": 40,
            }
        )
        report_type = env["school_report_card_type"].create(
            {
                "name": "TOUR SUB Mid-Term",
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
    def _create_teacher(cls, label):
        """Create a teacher with an employee and a user.

        :param str label: suffix of the names of the records
        :return: the new ``school_teacher``
        """
        env = cls.env
        partner = env["res.partner"].create({"name": "TOUR SUB %s Home" % label})
        user = env["res.users"].create(
            {
                "name": "TOUR SUB %s User" % label,
                "login": "tour_sub_teacher_%s" % label.lower(),
            }
        )
        employee = env["hr.employee"].create(
            {
                "name": "TOUR SUB %s Employee" % label,
                "company_id": env.ref("base.main_company").id,
                "address_home_id": partner.id,
                "user_id": user.id,
            }
        )
        return env["school_teacher"].create(
            {
                "name": "TOUR SUB %s" % label,
                "code": "/",
                "employee_id": employee.id,
            }
        )

    @classmethod
    def _create_student_card(cls, structure, homeroom):
        """Create an open enrollment and the report card of a student.

        :param structure: dict returned by ``_create_structure``
        :param homeroom: the ``school_homeroom`` of the enrollment
        :return: the new ``school_report_card``
        """
        env = cls.env
        contact = env["res.partner"].create({"name": "TOUR SUB Student Contact"})
        student = env["school_student"].create(
            {
                "name": "TOUR SUB Student",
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
        """Create a scored line of a subject split into two sub subjects.

        Each sub subject has its own main teacher with a teaching line in
        the homeroom, and the score of the subject is under the minimum
        score of 70.
        """
        super().setUpClass()
        env = cls.env
        cls.admin = env.ref("base.user_admin")
        structure = cls._create_structure()
        teachers = [cls._create_teacher(label) for label in ("Teacher A", "Teacher B")]
        homeroom = env["school_homeroom"].create(
            {
                "academic_year_id": structure["year"].id,
                "academic_term_id": structure["term"].id,
                "school_id": structure["school"].id,
                "grade_id": structure["grade"].id,
                "grade_class_id": structure["grade_class"].id,
                "teacher_id": teachers[0].id,
            }
        )
        subject = env["school_subject"].create(
            {
                "name": "TOUR SUB English",
                "code": "/",
                "grade_ids": [(6, 0, [structure["grade"].id])],
                "minimum_score_ids": [
                    (
                        0,
                        0,
                        {"grade_id": structure["grade"].id, "minimum_score": 70.0},
                    )
                ],
            }
        )
        for name, teacher in zip(("Conversation", "Grammar"), teachers):
            sub_subject = env["school_sub_subject"].create(
                {
                    "name": "TOUR SUB %s" % name,
                    "code": "/",
                    "subject_id": subject.id,
                }
            )
            assignment = env["school_teaching_assignment"].create(
                {
                    "teacher_id": teacher.id,
                    "academic_term_id": structure["term"].id,
                    "user_id": cls.admin.id,
                }
            )
            env["school_teaching_assignment_line"].create(
                {
                    "assignment_id": assignment.id,
                    "homeroom_id": homeroom.id,
                    "subject_id": subject.id,
                    "sub_subject_id": sub_subject.id,
                    "role": "main",
                    "weekly_hours": 2,
                }
            )
        card = cls._create_student_card(structure, homeroom)
        card.with_user(cls.admin).action_generate_lines()
        card.line_ids.filtered(lambda r: r.subject_id == subject).write(
            {"final_score": 60.0, "is_scored": True}
        )

    def test_create_sub_subject_documents(self):
        """Run the tour that creates a document per sub subject.

        IK: docs/create_remedial_enrichment/02-create-sub-subject-documents.md
        """
        self.start_tour(
            "/web",
            "ssi_school_remedial_enrichment_create_remedial_enrichment_create_sub_subject_documents",  # noqa: B950
            login="admin",
        )
