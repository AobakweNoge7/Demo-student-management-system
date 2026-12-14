
from app.database import check_connection

from app.services.student_services import StudentService
from app.services.grade_service import GradeService
from app.services.report_service import ReportService

from Operators.spms_menu import run_menu


def main():
    """Start the Student Performance Management System."""

    print("\nConnecting to SQL Server...")

    try:

        database = check_connection()

        # Safety check: use the test database during development
        if database != "STUDENTMANAGEMENTDB":
            raise RuntimeError(
                "The application must run against STUDENTMANAGEMENTD "
                "during development."
            )

        print("Database connection successful!")
        print("Connected database:", database)

        # Create service objects
        student_service = StudentService()
        grade_service = GradeService()
        report_service = ReportService(student_service, grade_service)

        # Start the application menu
        run_menu(
            student_service,
            grade_service,
            report_service
        )

    except Exception as error:

        print("\nApplication startup failed:")
        print(error)


if __name__ == "__main__":
    main()
