from decimal import Decimal, InvalidOperation

from app.database import open_connection

from app.Exceptions import (
    AssessmentNotFoundError,
    StudentEnrollmentNotFoundError,
    DuplicateGradeError,
    InvalidGradeError,
    GradeNotFoundError
)


class GradeRepository:
    """Handle database operations related to student grades."""

    # RECORD STUDENT GRADE

    def record_grade(
            self,
            student_id: int,
            assessment_id: int,
            score_obtained: Decimal,
            feedback: str | None = None
    ) -> int:
        """
        Record a student's assessment mark.

        Returns:
            The newly generated GradeID.
        """

        # Convert the score into a Decimal
        try:
            score_obtained = Decimal(str(score_obtained))

        except (InvalidOperation, ValueError, TypeError):
            raise InvalidGradeError(
                "Score must be a valid number."
            ) from None

        if not score_obtained.is_finite() or score_obtained < 0:
            raise InvalidGradeError(
                "Score must be a non-negative finite number."
            )

        # Establish database connection
        with open_connection() as connection:

            cursor = connection.cursor()

            try:

                # STEP 1: Retrieve assessment information
                cursor.execute(
                    """
                    SELECT
                        AssessmentID,
                        ClassID,
                        AcademicYearID,
                        MaxScore
                    FROM dbo.Assessments
                    WHERE AssessmentID = ?;
                    """,
                    assessment_id
                )

                assessment = cursor.fetchone()

                # Check whether assessment exists
                if assessment is None:
                    raise AssessmentNotFoundError(
                        f"Assessment {assessment_id} was not found."
                    )

                # Retrieve assessment details
                class_id = int(assessment.ClassID)
                academic_year_id = int(assessment.AcademicYearID)

                max_score = Decimal(
                    str(assessment.MaxScore)
                )

                # STEP 2: Validate maximum score
                if score_obtained > max_score:
                    raise InvalidGradeError(
                        f"Score cannot exceed the maximum mark "
                        f"of {max_score}."
                    )

                # STEP 3: Find the student's matching enrollment
                cursor.execute(
                    """
                    SELECT
                        se.EnrollmentID
                    FROM dbo.Students AS s
                    INNER JOIN dbo.StudentEnrollments AS se
                        ON se.StudentID = s.StudentID
                    WHERE s.StudentID = ?
                    AND se.ClassID = ?
                    AND se.AcademicYearID = ?;
                    """,
                    student_id,
                    class_id,
                    academic_year_id
                )

                enrollment = cursor.fetchone()

                if enrollment is None:
                    raise StudentEnrollmentNotFoundError(
                        "Student does not have an enrollment "
                        "in the assessment's class and academic year."
                    )

                enrollment_id = int(enrollment.EnrollmentID)

                # STEP 4: Check for an existing grade
                cursor.execute(
                    """
                    SELECT GradeID
                    FROM dbo.Grades
                    WHERE AssessmentID = ?
                    AND EnrollmentID = ?;
                    """,
                    assessment_id,
                    enrollment_id
                )

                existing_grade = cursor.fetchone()

                if existing_grade is not None:
                    raise DuplicateGradeError(
                        "A grade already exists for this student "
                        "and assessment."
                    )

                # STEP 5: Insert the grade

                cursor.execute(
                    """
                    SET NOCOUNT ON;

                    DECLARE @InsertedGrade TABLE (
                        GradeID INT
                    );

                    INSERT INTO dbo.Grades
                        (AssessmentID, EnrollmentID, ClassID,
                         AcademicYearID, ScoreObtained, Feedback)

                    OUTPUT INSERTED.GradeID
                    INTO @InsertedGrade (GradeID)

                    VALUES (?, ?, ?, ?, ?, ?);

                    SELECT GradeID
                    FROM @InsertedGrade;
                    """,
                    assessment_id,
                    enrollment_id,
                    class_id,
                    academic_year_id,
                    score_obtained,
                    feedback
                )

                # Move through intermediate results until
                # SQL Server returns an actual result set.
                while cursor.description is None:

                    if not cursor.nextset():
                        raise RuntimeError(
                            "SQL Server did not return the GradeID result set."
                        )

                # Retrieve the generated GradeID
                grade_row = cursor.fetchone()

                if grade_row is None:
                    raise RuntimeError(
                        "SQL Server did not return GradeID."
                    )

                grade_id = int(grade_row[0])


            finally:
                cursor.close()

        # The connection context commits after a successful operation.
        return grade_id

    # RETRIEVE STUDENT GRADES

    def get_grades_for_student(
            self,
            student_id: int
    ) -> list[dict]:
        """
        Retrieve all assessment results for a student.

        Returns:
            A list of dictionaries containing assessment results.
        """

        with open_connection() as connection:

            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    SELECT
                        StudentID,
                        AdmissionNumber,
                        FirstName,
                        LastName,
                        ClassName,
                        YearName,
                        TermName,
                        SubjectCode,
                        SubjectName,
                        AssessmentName,
                        AssessmentType,
                        ScoreObtained,
                        MaxScore,
                        WeightPercentage,
                        ScorePercentage,
                        RecordedAt
                    FROM dbo.vw_StudentAssessmentResults
                    WHERE StudentID = ?
                    ORDER BY
                        YearName,
                        TermName,
                        SubjectName,
                        AssessmentName;
                    """,
                    student_id
                )

                # Retrieve all matching records
                rows = cursor.fetchall()

                # Retrieve column names
                columns = [
                    column[0] for column in cursor.description
                ]

            finally:
                cursor.close()

        # Convert database rows into dictionaries
        results = [
            dict(zip(columns, tuple(row)))
            for row in rows
        ]

        return results


    # UPDATE AN EXISTING GRADE

    def update_grade(
        self,
        student_id: int,
        assessment_id: int,
        score_obtained: Decimal,
        feedback: str | None = None
    ) -> int:
        """
        Update an existing assessment grade.

        Returns:
            The GradeID of the updated record.
        """

        # STEP 1: Convert score to Decimal
        try:
            score_obtained = Decimal(str(score_obtained))

        except (InvalidOperation, ValueError, TypeError):
            raise InvalidGradeError(
                "Score must be a valid number."
            ) from None

        if not score_obtained.is_finite() or score_obtained < 0:
            raise InvalidGradeError(
                "Score must be a non-negative finite number."
            )

        # STEP 2: Establish database connection
        with open_connection() as connection:

            cursor = connection.cursor()

            try:

                # STEP 3: Retrieve assessment information
                cursor.execute(
                    """
                    SELECT
                        ClassID,
                        AcademicYearID,
                        MaxScore
                    FROM dbo.Assessments
                    WHERE AssessmentID = ?;
                    """,
                    assessment_id
                )

                assessment = cursor.fetchone()

                if assessment is None:
                    raise AssessmentNotFoundError(
                        f"Assessment {assessment_id} was not found."
                    )

                class_id = int(assessment.ClassID)
                academic_year_id = int(assessment.AcademicYearID)

                max_score = Decimal(
                    str(assessment.MaxScore)
                )

                # STEP 4: Validate maximum score
                if score_obtained > max_score:
                    raise InvalidGradeError(
                        f"Score cannot exceed the maximum mark "
                        f"of {max_score}."
                    )

                # STEP 5: Find matching student enrollment
                cursor.execute(
                    """
                    SELECT se.EnrollmentID
                    FROM dbo.Students AS s
                    INNER JOIN dbo.StudentEnrollments AS se
                        ON se.StudentID = s.StudentID
                   WHERE s.StudentID = ?
                   AND se.ClassID = ?
                   AND se.AcademicYearID = ?;
                    """,
                    student_id,
                    class_id,
                    academic_year_id
                )

                enrollment = cursor.fetchone()

                if enrollment is None:
                    raise StudentEnrollmentNotFoundError(
                        "Student does not have an enrollment "
                        "in the assessment's class and academic year."
                    )

                enrollment_id = int(enrollment.EnrollmentID)

                # STEP 6: Find the existing grade
                cursor.execute(
                    """
                    SELECT GradeID
                    FROM dbo.Grades
                    WHERE AssessmentID = ?
                    AND EnrollmentID = ?;
                    """,
                    assessment_id,
                    enrollment_id
                )

                existing_grade = cursor.fetchone()

                if existing_grade is None:
                    raise GradeNotFoundError(
                        "No existing grade was found for this "
                        "student and assessment."
                    )

                grade_id = int(existing_grade.GradeID)

                # STEP 7: Update the existing grade
                cursor.execute(
                    """
                    UPDATE dbo.Grades
                    SET
                        ScoreObtained = ?,
                        Feedback = ?
                    WHERE GradeID = ?;
                    """,
                    score_obtained,
                    feedback,
                    grade_id
                )

            finally:
                cursor.close()

        # STEP 8: Return the existing GradeID
        return grade_id

