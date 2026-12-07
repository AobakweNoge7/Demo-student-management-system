
from datetime import date

from app.database import check_connection
from app.services.student_services import StudentService
from app.Exceptions import (
    DuplicateStudentError,
    InvalidStudentError,
    StudentNotFoundError
)


# Make sure we are using the test database
database = check_connection()

if database != "STUDENTMANAGEMENTDB":
    raise RuntimeError("Tests must use STUDENTMANAGEMENTDB.")


# Create the service object
service = StudentService()


# 1. REGISTER STUDENT
print("\n----- STUDENT REGISTRATION -----")

student_id, enrollment_id = service.register_student(
    admission_number="SPMS-SERVICE-001",
    first_name=" john ",
    last_name=" SMITH ",
    class_id=1,             # Replace with actual ClassID
    academic_year_id=1,     # Replace with actual AcademicYearID
    date_of_birth=date(2008, 5, 12),
    email="JOHN@EXAMPLE.COM"
)

print("Student registered!")
print("Student ID:", student_id)
print("Enrollment ID:", enrollment_id)


# 2. SEARCH STUDENT
print("\n----- STUDENT SEARCH -----")

student = service.search_student("spms-service-001")

print(student)


# 3. UPDATE STUDENT
print("\n----- STUDENT UPDATE -----")

updated = service.update_student(
    admission_number="SPMS-SERVICE-001",
    first_name="Jonathan",
    last_name="Smith",
    date_of_birth=date(2008, 5, 12),
    email="jonathan@example.com"
)

print("Update successful:", updated)


# 4. VERIFY UPDATED INFORMATION
print("\n----- UPDATED STUDENT -----")

student = service.search_student("SPMS-SERVICE-001")

print("Name:", student.first_name, student.last_name)
print("Email:", student.email)


# 5. TEST DUPLICATE REGISTRATION
print("\n----- DUPLICATE VALIDATION -----")

try:
    service.register_student(
        admission_number="SPMS-SERVICE-001",
        first_name="Peter",
        last_name="Jones",
        class_id=1,
        academic_year_id=1
    )

except DuplicateStudentError as error:
    print("Duplicate correctly rejected:", error)
