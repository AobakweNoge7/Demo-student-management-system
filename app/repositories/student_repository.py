
from datetime import date

from app.database import open_connection

from app.models.student_record import StudentRecord


class StudentRepository:
    """Handle student database operations."""

    def register_student(
        self,
        admission_number: str,
        first_name: str,
        last_name: str,
        class_id: int,
        academic_year_id: int,
        date_of_birth: date | None = None,
        email: str | None = None
    ) -> tuple[int, int]:
        """Register a student and create their class enrollment."""

        with open_connection() as connection:

            cursor = connection.cursor()

            try:
                # Insert student information
                cursor.execute(
                    """
                    INSERT INTO dbo.Students
                        (AdmissionNumber, FirstName, LastName,
                         DateOfBirth, Email)
                    OUTPUT INSERTED.StudentID
                    VALUES (?, ?, ?, ?, ?);
                    """,
                    admission_number,
                    first_name,
                    last_name,
                    date_of_birth,
                    email
                )

                student_row = cursor.fetchone()

                if student_row is None:
                    raise RuntimeError(
                        "SQL Server did not return StudentID."
                    )

                student_id = int(student_row[0])

                # Insert the student's class enrollment
                cursor.execute(
                    """
                    INSERT INTO dbo.StudentEnrollments
                        (StudentID, ClassID, AcademicYearID)
                    OUTPUT INSERTED.EnrollmentID
                    VALUES (?, ?, ?);
                    """,
                    student_id,
                    class_id,
                    academic_year_id
                )

                enrollment_row = cursor.fetchone()

                if enrollment_row is None:
                    raise RuntimeError(
                        "SQL Server did not return EnrollmentID."
                    )

                enrollment_id = int(enrollment_row[0])

            finally:
                cursor.close()

        return student_id, enrollment_id

    def find_by_admission_number(
        self,
        admission_number: str
    ) -> StudentRecord | None:
        """Find a student using their admission number."""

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
                        DateOfBirth,
                        Email,
                        DateRegistered,
                        IsActive
                    FROM dbo.Students
                    WHERE AdmissionNumber = ?;
                    """,
                    admission_number
                )

                row = cursor.fetchone()

            finally:
                cursor.close()

        if row is None:
            return None

        return StudentRecord(
            student_id=int(row[0]),
            admission_number=str(row[1]),
            first_name=str(row[2]),
            last_name=str(row[3]),
            date_of_birth=row[4],
            email=row[5],
            date_registered=row[6],
            is_active=bool(row[7])
        )

    def update_student(
            self,
            student_id: int,
            first_name: str,
            last_name: str,
            date_of_birth=None,
            email=None
    ) -> bool:
        """Update student information using StudentID."""

        with open_connection() as connection:

            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    UPDATE dbo.Students
                    SET
                        FirstName = ?,
                        LastName = ?,
                        DateOfBirth = ?,
                        Email = ?
                    WHERE StudentID = ?;
                    """,
                    first_name,
                    last_name,
                    date_of_birth,
                    email,
                    student_id
                )

                updated = cursor.rowcount > 0

            finally:
                cursor.close()

        return updated

    def find_by_student_id(self, student_id: int) -> StudentRecord | None:
        """Find a student using their StudentID."""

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
                        DateOfBirth,
                        Email,
                        DateRegistered,
                        IsActive
                    FROM dbo.Students
                    WHERE StudentID = ?;
                    """,
                    student_id
                )

                row = cursor.fetchone()

            finally:
                cursor.close()

        if row is None:
            return None

        return StudentRecord(
            student_id=int(row[0]),
            admission_number=str(row[1]),
            first_name=str(row[2]),
            last_name=str(row[3]),
            date_of_birth=row[4],
            email=row[5],
            date_registered=row[6],
            is_active=bool(row[7])
        )