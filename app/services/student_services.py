
from datetime import date

from app.Exceptions import (
    DuplicateStudentError,
    InvalidStudentError,
    StudentNotFoundError
)

from app.repositories.student_repository import StudentRepository


class StudentService:
    """Manage student-related business operations."""

    def __init__(self, repository=None):
        self.repository = repository or StudentRepository()

    # VALIDATION METHODS

    @staticmethod
    def validate_admission_number(admission_number):

        if not isinstance(admission_number, str):
            raise InvalidStudentError(
                "Admission number must be text."
            )

        admission_number = admission_number.strip().upper()

        if not admission_number:
            raise InvalidStudentError(
                "Admission number cannot be empty."
            )

        return admission_number

    @staticmethod
    def validate_name(name, field_name):

        if not isinstance(name, str):
            raise InvalidStudentError(
                f"{field_name} must be text."
            )

        name = " ".join(name.strip().split())

        if not name:
            raise InvalidStudentError(
                f"{field_name} cannot be empty."
            )

        valid = all(
            character.isalpha() or character in " -'"
            for character in name
        )

        if not valid or not any(
            character.isalpha() for character in name
        ):
            raise InvalidStudentError(
                f"{field_name} contains invalid characters."
            )

        return name.title()

    @staticmethod
    def validate_id(value, field_name):

        if type(value) is not int or value <= 0:
            raise InvalidStudentError(
                f"{field_name} must be a positive whole number."
            )

        return value

    @staticmethod
    def validate_date_of_birth(date_of_birth):

        if date_of_birth is not None:

            if not isinstance(date_of_birth, date):
                raise InvalidStudentError(
                    "Date of birth must be a valid date."
                )

            if date_of_birth > date.today():
                raise InvalidStudentError(
                    "Date of birth cannot be in the future."
                )

        return date_of_birth

    @staticmethod
    def validate_email(email):

        if email is None:
            return None

        if not isinstance(email, str):
            raise InvalidStudentError(
                "Email must be text."
            )

        email = email.strip()

        if not email:
            return None

        if email.count("@") != 1:
            raise InvalidStudentError(
                "Invalid email address."
            )

        local_part, domain = email.split("@")

        if (
            not local_part
            or "." not in domain
            or domain.startswith(".")
            or domain.endswith(".")
        ):
            raise InvalidStudentError(
                "Invalid email address."
            )

        return email.lower()

    # STUDENT REGISTRATION

    def register_student(
        self,
        admission_number,
        first_name,
        last_name,
        class_id,
        academic_year_id,
        date_of_birth=None,
        email=None
    ):

        admission_number = self.validate_admission_number(
            admission_number
        )

        first_name = self.validate_name(
            first_name, "First name"
        )

        last_name = self.validate_name(
            last_name, "Last name"
        )

        class_id = self.validate_id(
            class_id, "Class ID"
        )

        academic_year_id = self.validate_id(
            academic_year_id, "Academic year ID"
        )

        date_of_birth = self.validate_date_of_birth(
            date_of_birth
        )

        email = self.validate_email(email)

        # Check for duplicate admission numbers
        existing_student = (
            self.repository.find_by_admission_number(
                admission_number
            )
        )

        if existing_student is not None:
            raise DuplicateStudentError(
                f"Student {admission_number} already exists."
            )

        # Save student and enrollment
        return self.repository.register_student(
            admission_number=admission_number,
            first_name=first_name,
            last_name=last_name,
            class_id=class_id,
            academic_year_id=academic_year_id,
            date_of_birth=date_of_birth,
            email=email
        )

    # STUDENT SEARCHING

    def search_student(self, student_id):

        student_id = self.validate_id(
            student_id, "Student ID"
        )

        return self.repository.find_by_student_id(
            student_id
        )

    # STUDENT UPDATING

    def update_student(
            self,
            student_id,
            first_name,
            last_name,
            date_of_birth=None,
            email=None
    ):

        # Validate StudentID
        student_id = self.validate_id(
            student_id, "Student ID"
        )

        # Check whether student exists
        existing_student = self.repository.find_by_student_id(
            student_id
        )

        if existing_student is None:
            raise StudentNotFoundError(
                f"Student ID {student_id} was not found."
            )

        # Validate new information
        first_name = self.validate_name(
            first_name, "First name"
        )

        last_name = self.validate_name(
            last_name, "Last name"
        )

        date_of_birth = self.validate_date_of_birth(
            date_of_birth
        )

        email = self.validate_email(email)

        # Update database record
        updated = self.repository.update_student(
            student_id=student_id,
            first_name=first_name,
            last_name=last_name,
            date_of_birth=date_of_birth,
            email=email
        )

        if not updated:
            raise StudentNotFoundError(
                f"Student ID {student_id} was not found."
            )

        return updated
