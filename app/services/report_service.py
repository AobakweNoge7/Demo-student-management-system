
from decimal import Decimal

from app.Exceptions import StudentNotFoundError


class ReportService:
    """Generate student academic performance reports."""

    TEST_WEIGHT = Decimal("40.00")
    EXAM_WEIGHT = Decimal("60.00")

    def __init__(self, student_service, grade_service):
        self.student_service = student_service
        self.grade_service = grade_service

    def get_student_academic_report(self, student_id):
        """Generate a weighted academic report for one student."""

        #  Find the student
        student = self.student_service.search_student(student_id)

        if student is None:
            raise StudentNotFoundError(
                f"Student ID {student_id} was not found."
            )

        # Retrieve all assessment results
        grades = self.grade_service.get_grades_for_student(student_id)

        # Group results by year, term and subject
        grouped_results = {}

        for grade in grades:
            group_key = (
                grade["YearName"],
                grade["TermName"],
                grade["SubjectName"]
            )

            if group_key not in grouped_results:
                grouped_results[group_key] = {
                    "Test": None,
                    "Examination": None,
                    "assessment_count": 0
                }

            assessment_type = str(
                grade["AssessmentType"]
            ).strip().lower()

            percentage = Decimal(
                str(grade["ScorePercentage"])
            )

            weight = Decimal(
                str(grade["WeightPercentage"])
            )

            result = {
                "percentage": percentage,
                "weight": weight
            }

            if assessment_type == "test":
                if grouped_results[group_key]["Test"] is not None:
                    raise ValueError(
                        f"More than one Test result was found for "
                        f"{grade['SubjectName']}."
                    )

                grouped_results[group_key]["Test"] = result

            elif assessment_type == "examination":
                if grouped_results[group_key]["Examination"] is not None:
                    raise ValueError(
                        f"More than one Examination result was found for "
                        f"{grade['SubjectName']}."
                    )

                grouped_results[group_key]["Examination"] = result

            else:
                raise ValueError(
                    f"Unsupported assessment type: "
                    f"{grade['AssessmentType']}. "
                    "Only Test and Examination are supported "
                    "by the 40/60 grading system."
                )

            grouped_results[group_key]["assessment_count"] += 1

        #  Calculate the weighted subject averages
        subject_results = []

        for key, values in grouped_results.items():

            year, term, subject = key

            test = values["Test"]
            examination = values["Examination"]

            test_percentage = (
                test["percentage"] if test is not None else None
            )

            exam_percentage = (
                examination["percentage"]
                if examination is not None else None
            )

            weighted_average = None
            status = "PENDING"

            # Both marks must exist before calculating the final result
            if test is not None and examination is not None:

                # Confirm the assessment weights are correct
                if test["weight"] != self.TEST_WEIGHT:
                    raise ValueError(
                        f"{subject}: Test weight must be 40%, "
                        f"but the database contains {test['weight']}%."
                    )

                if examination["weight"] != self.EXAM_WEIGHT:
                    raise ValueError(
                        f"{subject}: Examination weight must be 60%, "
                        f"but the database contains "
                        f"{examination['weight']}%."
                    )

                weighted_average = (
                    (test_percentage * self.TEST_WEIGHT / Decimal("100"))
                    +
                    (exam_percentage * self.EXAM_WEIGHT / Decimal("100"))
                )

                status = "COMPLETED"

            year, term, subject = key

            subject_results.append({
                "YearName": year,
                "TermName": term,
                "SubjectName": subject,
                "AssessmentCount": values["assessment_count"],
                "TestPercentage": test_percentage,
                "ExamPercentage": exam_percentage,
                "WeightedAverage": weighted_average,
                "Status": status
            })

        #  Calculate the overall average
        completed_results = [
            result for result in subject_results
            if result["WeightedAverage"] is not None
        ]

        if completed_results:

            overall_average = (
                sum(
                    result["WeightedAverage"]
                    for result in completed_results
                )
                / Decimal(len(completed_results))
            )

            highest = max(
                completed_results,
                key=lambda result: result["WeightedAverage"]
            )

            lowest = min(
                completed_results,
                key=lambda result: result["WeightedAverage"]
            )

        else:
            overall_average = None
            highest = None
            lowest = None

        # Return the report
        return {
            "student": student,
            "total_assessments": len(grades),
            "subject_results": subject_results,
            "completed_subjects": len(completed_results),
            "overall_average": overall_average,
            "highest": highest,
            "lowest": lowest
        }
