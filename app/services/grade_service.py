from decimal import Decimal, InvalidOperation

from app.Exceptions import InvalidGradeError

from app.repositories.grade_repository import GradeRepository


class GradeService:
    """Manage grade-related application operations."""

    def __init__(self, repository=None):
        self.repository = repository or GradeRepository()

    # VALIDATION METHODS
    @staticmethod
    def validate_student_id(student_id):

        if type(student_id) is not int or student_id <= 0:
            raise InvalidGradeError(
                "Student ID must be a positive whole number."
            )

        return student_id

    @staticmethod
    def validate_admission_number(admission_number):

        if not isinstance(admission_number, str):
            raise InvalidGradeError(
                "Admission number must be text."
            )

        admission_number = admission_number.strip().upper()

        if not admission_number:
            raise InvalidGradeError(
                "Admission number cannot be empty."
            )

        return admission_number

    @staticmethod
    def validate_assessment_id(assessment_id):

        if type(assessment_id) is not int or assessment_id <= 0:
            raise InvalidGradeError(
                "Assessment ID must be a positive whole number."
            )

        return assessment_id

    @staticmethod
    def validate_score(score):

        try:
            score = Decimal(str(score))

        except (InvalidOperation, ValueError, TypeError):
            raise InvalidGradeError(
                "Score must be a valid number."
            ) from None

        if not score.is_finite():
            raise InvalidGradeError(
                "Score must be a finite number."
            )

        if score < 0:
            raise InvalidGradeError(
                "Score cannot be negative."
            )

        return score

    @staticmethod
    def validate_feedback(feedback):

        if feedback is None:
            return None

        if not isinstance(feedback, str):
            raise InvalidGradeError(
                "Feedback must be text."
            )

        feedback = feedback.strip()

        if not feedback:
            return None

        if len(feedback) > 500:
            raise InvalidGradeError(
                "Feedback cannot exceed 500 characters."
            )

        return feedback

    # GRADE RECORDING

    def record_grade(
            self,
            student_id,
            assessment_id,
            score_obtained,
            feedback=None
    ):

        # Validate admission number
        student_id = self.validate_student_id(student_id)

        # Validate assessment ID
        assessment_id = self.validate_assessment_id(
            assessment_id
        )

        # Validate score
        score_obtained = self.validate_score(
            score_obtained
        )

        # Validate feedback
        feedback = self.validate_feedback(feedback)

        # Send validated information to repository
        return self.repository.record_grade(
            student_id=student_id,
            assessment_id=assessment_id,
            score_obtained=score_obtained,
            feedback=feedback
        )


    # UPDATE AN EXISTING GRADE

    def update_grade(
            self,
            student_id,
            assessment_id,
            score_obtained,
            feedback=None
    ):
        """Validate and update an existing student grade."""

        # STEP 1: Validate admission number
        student_id = self.validate_student_id(student_id)

        # STEP 2: Validate assessment ID
        assessment_id = self.validate_assessment_id(
            assessment_id
        )

        # STEP 3: Validate score
        score_obtained = self.validate_score(
            score_obtained
        )

        # STEP 4: Validate feedback
        feedback = self.validate_feedback(feedback)

        # STEP 5: Call repository to update the grade
        return self.repository.update_grade(
            student_id=student_id,
            assessment_id=assessment_id,
            score_obtained=score_obtained,
            feedback=feedback
        )


    # GRADE RETRIEVAL

    def get_grades_for_student(self, student_id):

        student_id = self.validate_student_id(student_id)

        # Retrieve grades from SQL Server
        return self.repository.get_grades_for_student(student_id)


