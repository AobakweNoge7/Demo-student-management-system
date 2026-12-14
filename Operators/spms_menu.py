from app.Exceptions import GradebookError

from Operators.spms_validators import (
    get_positive_integer,
    get_optional_date,
    get_optional_text
)




def display_menu():
    """Display the main SPMS menu."""

    print("\n" + "=" * 65)
    print("          STUDENT PERFORMANCE MANAGEMENT SYSTEM")
    print("=" * 65)

    print("\n---------------- STUDENT MANAGEMENT ----------------")
    print("1. Register New Student")
    print("2. Search Student")
    print("3. Update Student Details")

    print("\n---------------- GRADE MANAGEMENT ------------------")
    print("4. Record Student Grade")
    print("5. Update Student Grade")
    print("6. Retrieve Student Grades")

    print("\n------------- REPORTS AND PERFORMANCE ---------------")
    print("7. View Student Academic Report")

    print("\n------------------------------------------------------")
    print("0. Exit System")
    print("=" * 65)



def register_student_menu(student_service):
    """Collect information and register a student."""

    print("\n----- STUDENT REGISTRATION -----")

    admission_number = input(
        "Enter Admission Number: "
    )

    first_name = input(
        "Enter First Name: "
    )

    last_name = input(
        "Enter Last Name: "
    )

    date_of_birth = get_optional_date(
        "Enter Date of Birth (YYYY-MM-DD, optional): "
    )

    email = get_optional_text(
        "Enter Email (optional): "
    )

    class_id = get_positive_integer(
        "Enter Class ID: "
    )

    academic_year_id = get_positive_integer(
        "Enter Academic Year ID: "
    )

    try:

        student_id, enrollment_id = (
            student_service.register_student(
                admission_number=admission_number,
                first_name=first_name,
                last_name=last_name,
                class_id=class_id,
                academic_year_id=academic_year_id,
                date_of_birth=date_of_birth,
                email=email
            )
        )

        print("\nStudent registered successfully!")
        print("Student ID:", student_id)
        print("Enrollment ID:", enrollment_id)

    except GradebookError as error:
        print("\nRegistration failed:", error)

    except Exception as error:
        print("\nDatabase operation failed:", error)


def search_student_menu(student_service):
    """Search for a student using admission number."""

    print("\n----- SEARCH STUDENT -----")

    student_id = get_positive_integer(
        "Enter Student ID: "
    )

    try:

        student = student_service.search_student(student_id)

        if student is None:
            print("\nStudent not found.")
            return

        print("\n----- STUDENT DETAILS -----")

        print("Student ID:", student.student_id)
        print("Admission Number:", student.admission_number)

        print(
            "Full Name:",
            student.first_name,
            student.last_name
        )

        print("Date of Birth:", student.date_of_birth)
        print("Email:", student.email)
        print("Date Registered:", student.date_registered)
        print("Active:", student.is_active)

    except GradebookError as error:
        print("\nSearch failed:", error)

    except Exception as error:
        print("\nDatabase operation failed:", error)


def update_student_menu(student_service):
    """Find a student and update their information."""

    print("\n----- UPDATE STUDENT -----")

    student_id = get_positive_integer(
        "Enter Student ID: "
    )

    try:

        student = student_service.search_student(student_id)

        if student is None:
            print("\nStudent not found.")
            return

        print("\nCurrent student information:")
        print("Name:", student.first_name, student.last_name)
        print("Email:", student.email)
        print("Date of Birth:", student.date_of_birth)

        print("\nEnter new information.")
        print("Press Enter to keep the current value.")
        print("Type CLEAR to remove optional information.")

        first_name = input(
            "New First Name: "
        ).strip()

        last_name = input(
            "New Last Name: "
        ).strip()

        if first_name == "":
            first_name = student.first_name

        if last_name == "":
            last_name = student.last_name

        date_of_birth = get_optional_date(
            "New Date of Birth (YYYY-MM-DD): ",
            student.date_of_birth
        )

        email = get_optional_text(
            "New Email: ",
            student.email
        )

        # Perform update through the service
        updated = student_service.update_student(
            student_id=student_id,
            first_name=first_name,
            last_name=last_name,
            date_of_birth=date_of_birth,
            email=email
        )

        if updated:
            print("\nStudent updated successfully.")

    except GradebookError as error:
        print("\nUpdate failed:", error)

    except Exception as error:
        print("\nDatabase operation failed:", error)


def record_grade_menu(grade_service):
    """Collect information and record a student assessment grade."""

    print("\n----- RECORD GRADE -----")

    student_id = get_positive_integer(
        "Enter Student ID: "
    )

    assessment_id = get_positive_integer(
        "Enter Assessment ID: "
    )

    score = input(
        "Enter Score Obtained: "
    )

    feedback = input(
        "Enter Feedback (optional): "
    ).strip()

    if feedback == "":
        feedback = None

    try:

        grade_id = grade_service.record_grade(
            student_id=student_id,
            assessment_id=assessment_id,
            score_obtained=score,
            feedback=feedback
        )

        print("\nGrade recorded successfully!")
        print("Grade ID:", grade_id)

    except GradebookError as error:
        print("\nGrade recording failed:", error)

    except Exception as error:
        print("\nDatabase operation failed:", error)


def update_grade_menu(grade_service):
    """Update an existing student assessment grade."""

    print("\n----- UPDATE GRADE -----")

    student_id = get_positive_integer(
        "Enter Student ID: "
    )

    assessment_id = get_positive_integer(
        "Enter Assessment ID: "
    )

    new_score = input(
        "Enter Corrected Score: "
    )

    feedback = input(
        "Enter Updated Feedback: "
    ).strip()

    if feedback == "":
        feedback = None

    try:

        grade_id = grade_service.update_grade(
            student_id=student_id,
            assessment_id=assessment_id,
            score_obtained=new_score,
            feedback=feedback
        )

        print("\nGrade updated successfully!")
        print("Grade ID:", grade_id)

    except GradebookError as error:
        print("\nGrade update failed:", error)

    except Exception as error:
        print("\nDatabase operation failed:", error)


def retrieve_grades_menu(grade_service):
    """Retrieve and display a student's academic results."""

    print("\n----- STUDENT ACADEMIC REPORT -----")

    student_id = get_positive_integer(
        "Enter Student ID: "
    )

    try:
        grades = grade_service.get_grades_for_student(student_id)

        if not grades:
            print("\nNo assessment results found.")
            return

        first = grades[0]

        print("\nStudent:",
              first["FirstName"],
              first["LastName"])

        print("Admission Number:", first["AdmissionNumber"])

        print("\n" + "-" * 65)

        for grade in grades:

            print("\nSubject:", grade["SubjectName"])
            print("Assessment:", grade["AssessmentName"])

            print(
                f"Score: {grade['ScoreObtained']}"
                f" / {grade['MaxScore']}"
            )

            print(
                "Percentage:",
                grade["ScorePercentage"],
                "%"
            )

            print("Term:", grade["TermName"])
            print("-" * 65)

    except GradebookError as error:
        print("\nReport retrieval failed:", error)

    except Exception as error:
        print("\nDatabase operation failed:", error)


def view_academic_report_menu(report_service):
    """Display a student's academic performance summary."""

    print("\n" + "=" * 65)
    print("                  STUDENT ACADEMIC REPORT")
    print("=" * 65)

    # Collect StudentID
    student_id = get_positive_integer(
        "Enter Student ID: "
    )

    try:

        # Generate the report
        report = report_service.get_student_academic_report(
            student_id
        )

        student = report["student"]

        #  Display student information
        print("\nSTUDENT INFORMATION")
        print("-" * 65)

        print("Student ID:", student.student_id)
        print("Admission Number:", student.admission_number)

        print(
            "Full Name:",
            student.first_name,
            student.last_name
        )

        print("Date of Birth:", student.date_of_birth)
        print("Email:", student.email)

        # Check whether assessment results exist
        if not report["subject_results"]:

            print("\nNo assessment results available.")
            return


        #  Display subject performance
        print("\nSUBJECT PERFORMANCE")
        print("-" * 105)

        print(
            f"{'YEAR':<18}"
            f"{'TERM':<12}"
            f"{'SUBJECT':<22}"
            f"{'TEST':<12}"
            f"{'FINAL EXAM':<15}"
            f"{'AVERAGE':<14}"
            f"{'STATUS':<12}"
        )

        print("-" * 105)

        for result in report["subject_results"]:

            test = (
                f"{result['TestPercentage']:.2f}%"
                if result["TestPercentage"] is not None
                else "PENDING"
            )

            exam = (
                f"{result['ExamPercentage']:.2f}%"
                if result["ExamPercentage"] is not None
                else "PENDING"
            )

            average = (
                f"{result['WeightedAverage']:.2f}%"
                if result["WeightedAverage"] is not None
                else "PENDING"
            )

            print(
                f"{str(result['YearName']):<18}"
                f"{str(result['TermName']):<12}"
                f"{str(result['SubjectName']):<22}"
                f"{test:<12}"
                f"{exam:<15}"
                f"{average:<14}"
                f"{result['Status']:<12}"
            )

        print("-" * 105)

        # Display overall summary
        print("\nOVERALL PERFORMANCE SUMMARY")
        print("-" * 65)

        print(
            "Total Assessment Records:",
            report["total_assessments"]
        )

        print(
            "Completed Subjects:",
            report["completed_subjects"]
        )

        if report["overall_average"] is not None:

            print(
                "Overall Average:",
                f"{report['overall_average']:.2f}%"
            )

            highest = report["highest"]
            lowest = report["lowest"]

            print("\nHIGHEST PERFORMANCE")
            print("Subject:", highest["SubjectName"])
            print("Term:", highest["TermName"])
            print(
                "Average:",
                f"{highest['WeightedAverage']:.2f}%"
            )

            print("\nLOWEST PERFORMANCE")
            print("Subject:", lowest["SubjectName"])
            print("Term:", lowest["TermName"])
            print(
                "Average:",
                f"{lowest['WeightedAverage']:.2f}%"
            )

        else:
            print("Overall Average: PENDING")
            print("No completed subject results are available.")

        print("\n" + "=" * 65)
        print("             END OF ACADEMIC REPORT")
        print("=" * 65)

        #  Display lowest-performing subject
        lowest = report["lowest"]

        print("\nLOWEST PERFORMANCE")

        print("Subject:", lowest["SubjectName"])
        print("Term:", lowest["TermName"])

        print(
            "Average:",
            f"{lowest['WeightedAverage']:.2f}%"
        )

        print("\n" + "=" * 65)
        print("             END OF ACADEMIC REPORT")
        print("=" * 65)

    except GradebookError as error:
        print("\nAcademic report failed:", error)

    except Exception as error:
        print("\nUnable to generate academic report:", error)


def run_menu(student_service, grade_service, report_service):
    """Run the Student Performance Management System menu."""

    while True:

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            register_student_menu(student_service)

        elif choice == "2":

            search_student_menu(student_service)

        elif choice == "3":

            update_student_menu(student_service)

        elif choice == "4":

            record_grade_menu(grade_service)

        elif choice == "5":

            update_grade_menu(grade_service)


        elif choice == "6":

            retrieve_grades_menu(grade_service)


        elif choice == "7":

            view_academic_report_menu(report_service)


        elif choice == "0":

            print("\nExiting Student Performance Management System...")

            break
        else:

            print("\nInvalid option. Please select 0–6.")

        input("\nPress Enter to return to the main menu...")
