# Student Performance Management System (SPMS)

A Python and Microsoft SQL Server-based application for managing student records, academic assessments, grades and academic performance reporting.

![Project Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Database](https://img.shields.io/badge/Database-Microsoft%20SQL%20Server-red)
![Interface](https://img.shields.io/badge/Interface-Command%20Line-lightgrey)

---

## 1. Project Overview

The **Student Performance Management System (SPMS)** is a database-driven application developed to support the management of student information and academic performance within an educational institution.

The system provides functionality for registering students, maintaining student records, recording assessment marks, updating grades and generating academic performance reports.

The application is developed using Python, with Microsoft SQL Server serving as the database management system. Python communicates with the database through `pyodbc`.

The project follows a modular, layered architecture that separates database operations, business logic, data models and user interaction. This approach improves code organisation, maintainability and the ability to introduce additional functionality.

The current version operates through a Command-Line Interface (CLI). Future development will focus on improving academic administration, reporting, usability and system security.

### Project Information

| Attribute | Description |
|---|---|
| Project | Student Performance Management System |
| Abbreviation | SPMS |
| Project Status | In Development |
| Application Type | Command-Line Application |
| Programming Language | Python |
| Database | Microsoft SQL Server |
| Database Connectivity | pyodbc |
| Development Environment | PyCharm |
| Database Administration | SQL Server Management Studio |
| Version Control | Git and GitHub |

---

## 2. Project Objectives

The main objectives of SPMS are to:

- Provide a structured system for managing student academic information.
- Simplify student registration and record maintenance.
- Record, retrieve and update student assessment results.
- Calculate academic performance using assessment weighting rules.
- Generate student academic performance reports.
- Maintain data consistency through relational database constraints.
- Apply object-oriented programming and modular software design principles.
- Demonstrate practical integration between Python and Microsoft SQL Server.
- Establish a foundation for future academic analytics and reporting.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main application programming language |
| Object-Oriented Programming | Organising reusable application components |
| Microsoft SQL Server | Relational database management |
| SQL Server Management Studio | Database development and administration |
| pyodbc | Python-to-SQL Server connectivity |
| python-dotenv | Managing environment-based configuration |
| pytest | Automated testing |
| Ruff | Python linting and code quality |
| Git | Version control |
| GitHub | Source code hosting |
| PyCharm | Development environment |

---

## 4. System Architecture

SPMS uses a layered application structure to separate the responsibilities of different components.

### 4.1 Models

Models represent application entities and data structures.

They help organise information such as student records and other application data.

### 4.2 Repositories

Repositories handle communication with the SQL Server database.

Their responsibilities include:

- Inserting records.
- Retrieving records.
- Updating existing records.
- Executing parameterised SQL queries.
- Handling database-related operations.

### 4.3 Services

Services contain the application's business logic and validation rules.

They coordinate operations between repositories and the user interface.

For example, the student service handles student registration, searching and updating, while the grade service handles assessment marks and grade-related operations.

### 4.4 Operators

The Operators component handles command-line interaction.

It includes:

- Main application menus.
- Student management menus.
- Grade management menus.
- User input collection.
- Input validation.
- Displaying results and error messages.

### 4.5 Database

Microsoft SQL Server provides persistent data storage and enforces relationships and integrity rules between academic records.

This separation of responsibilities makes the application easier to maintain, test and extend.

---

## 5. Current System Features

The following features describe the current scope of the CLI application. Some functionality and calculations remain subject to further testing and refinement.

### 5.1 Student Management

The student management component supports:

- Registering new students.
- Assigning unique Student IDs.
- Recording student admission numbers.
- Capturing first and last names.
- Recording optional dates of birth.
- Recording optional email addresses.
- Assigning students to classes and academic years during registration.
- Searching for students using Student ID.
- Retrieving student information.
- Updating student details.

### 5.2 Grade Management

The grade management component handles student assessment results.

Its functionality includes:

- Recording assessment marks.
- Identifying students using Student ID.
- Associating marks with the relevant assessment.
- Validating marks against assessment maximum scores.
- Updating previously recorded marks.
- Retrieving individual student assessment results.
- Preventing duplicate grade records for the same assessment and student enrolment.

The database stores the actual marks obtained by students. Percentages are calculated using the assessment maximum score.

### 5.3 Assessment Weighting

The intended academic assessment policy uses two main assessment components:

| Assessment Component | Weight |
|---|---:|
| Test | 40% |
| Final Examination | 60% |
| **Total** | **100%** |

The weighted subject result is calculated using the following formula:

**Test contribution**

`(Test mark / Test maximum mark) × 40`

**Final examination contribution**

`(Examination mark / Examination maximum mark) × 60`

**Final subject result**

`Test contribution + Examination contribution`

For example:

- Test mark: 35/50
- Examination mark: 70/100

Calculation:

`(35 / 50 × 40) + (70 / 100 × 60)`

`28 + 42 = 70%`

The final subject result is therefore **70%**.

The system is being developed to ensure that the two assessment components are correctly configured and that incomplete results are not incorrectly presented as final subject averages.

### 5.4 Student Academic Reports

The academic reporting component provides a summary of an individual student's academic performance.

The report groups assessment results according to:

- Academic year.
- Academic term.
- Subject.

The report is designed to present:

- Student identification information.
- Number of recorded assessments.
- Subject performance averages.
- Overall performance summary.
- Highest-performing subject.
- Lowest-performing subject.

This provides a consolidated view of student academic results.

### 5.5 Input Validation and Error Handling

The application uses validation and exception handling to improve reliability.

Examples include:

- Validating positive integer identifiers.
- Handling invalid user input.
- Checking for missing student records.
- Handling invalid assessment references.
- Preventing invalid marks.
- Handling duplicate student and grade records.
- Displaying understandable error messages.

---

## 6. Application Preview

The current version uses a command-line interface to provide access to the system's main operations.

**Main menu screenshot**



![SPMS Main Menu](docs/images/main-menu.png)

*Figure 1: Main menu of the Student Performance Management System.*

**Academic report screenshot**



![SPMS Academic Report](docs/images/student-report.png)

*Figure 2: Example of a student academic performance report.*



---

## 7. Database Design

SPMS uses a relational database designed around student administration and academic performance management.

The database setup script defines the following core tables:

| Table | Responsibility |
|---|---|
| `Students` | Stores student personal and admission information |
| `Teachers` | Stores teacher information |
| `Classes` | Stores class information |
| `Subjects` | Stores available academic subjects |
| `AcademicYears` | Stores academic year information |
| `Terms` | Stores academic terms belonging to academic years |
| `StudentEnrollments` | Connects students to classes and academic years |
| `ClassSubjectAssignments` | Connects classes, subjects, teachers and academic years |
| `Assessments` | Stores assessment definitions, maximum marks and weights |
| `Grades` | Stores student assessment marks |

### 7.1 Database Relationships

The database establishes relationships between academic entities using primary keys and foreign keys.

Important relationships include:

- A student can have enrolment records.
- An enrolment connects a student to a class and academic year.
- A class can have multiple subject assignments.
- A teacher can be assigned to class subjects.
- A subject can have multiple assessments.
- An assessment belongs to a class-subject assignment and an academic term.
- A student enrolment can have multiple assessment results.
- Each grade is associated with an assessment and student enrolment.

### 7.2 Database Integrity

The database design incorporates:

- Primary key constraints.
- Foreign key constraints.
- Unique constraints.
- Check constraints.
- Default values.
- Supporting indexes.
- Triggers for selected validation rules.

Examples of database rules include:

- Preventing duplicate admission numbers.
- Preventing duplicate student enrolments within the same academic year.
- Preventing duplicate grades for the same assessment and enrolment.
- Preventing negative marks.
- Preventing marks above an assessment's maximum score.
- Preventing assessment weights from exceeding 100% for a subject and term.
- Ensuring assessment and enrolment class/year references are consistent.

### 7.3 Reporting View

The database includes the reporting view:

`dbo.vw_StudentAssessmentResults`

The view combines information from relevant student, enrolment, class, academic year, assessment, term, subject and grade tables.

It provides a convenient source for retrieving assessment results and calculating score percentages.

---

## 8. Project Structure

The project is organised into separate application, interface and database components.

```text
Student_Performance_Management_System/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── Exceptions.py
│   │
│   ├── models/
│   │   ├── Gradebook.py
│   │   ├── Student.py
│   │   ├── stu_model.py
│   │   └── student_record.py
│   │
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── student_repository.py
│   │   └── grade_repository.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── student_services.py
│       └── grade_service.py
│
├── Operators/
│   ├── __init__.py
│   ├── Menu.py
│   ├── Validations.py
│   ├── spms_menu.py
│   └── spms_validators.py
│
├── database/
│   ├── Database Setup Project.sql
│   └── DEMO DATA.sql
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md
```

Additional development and testing scripts may exist in the working project.

### Important Application Files

| File | Responsibility |
|---|---|
| `app/main.py` | Application entry point |
| `app/config.py` | Loads environment configuration and builds the database connection string |
| `app/database.py` | Manages database connections and transactions |
| `app/Exceptions.py` | Defines application-specific exceptions |
| `app/models/` | Contains application data models |
| `app/repositories/` | Contains database access operations |
| `app/services/` | Contains application logic and business rules |
| `Operators/` | Contains menus and input validation |
| `database/` | Contains SQL database setup and demonstration scripts |

---

## 9. System Requirements

The current development version requires:

- Windows operating system.
- Python installation compatible with the project dependencies.
- Microsoft SQL Server.
- SQL Server Management Studio (SSMS).
- Microsoft ODBC Driver 18 for SQL Server.
- Git (optional, for version control).
- PyCharm or another Python development environment.

---

## 10. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/AobakweNoge7/Demo-student-management-system.git
```

Navigate into the project directory:

```bash
cd Demo-student-management-system
```

Replace `YOUR_USERNAME` with the GitHub account that owns the repository.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### Step 4: Set Up SQL Server

1. Open SQL Server Management Studio.
2. Connect to your SQL Server instance.
3. Open `database/Database Setup Project.sql`.
4. Review the SQL script.
5. Execute the script to create the database objects.
6. Confirm that the tables and reporting view have been created.

The setup script should be reviewed to confirm which database name it creates and targets before execution.

### Step 5: Configure Environment Variables

Create a `.env` file in the root project directory.

Use `.env.example` as a template.

Example configuration:

```env
DB_DRIVER=ODBC Driver 18 for SQL Server
DB_SERVER=localhost\SQLEXPRESS
DB_DATABASE=SPMS_TEST_DB
DB_TRUSTED_CONNECTION=yes
DB_ENCRYPT=yes
DB_TRUST_SERVER_CERTIFICATE=yes
```

Update `DB_SERVER` to match your SQL Server instance name.

Update `DB_DATABASE` to match the database you intend to use.

**Important:** Never upload your actual `.env` file or private database credentials to GitHub.

### Step 6: Run the Application

From the project root, execute:

```bash
python -m app.main
```

Alternatively, use the virtual environment's Python executable:

```bash
.venv\Scripts\python.exe -m app.main
```

---

## 11. Application Menu

The current command-line interface provides the following operations:

```text
=============================================================
       STUDENT PERFORMANCE MANAGEMENT SYSTEM
=============================================================

---------------- STUDENT MANAGEMENT ----------------
1. Register New Student
2. Search Student
3. Update Student Details

---------------- GRADE MANAGEMENT ------------------
4. Record Student Grade
5. Update Student Grade
6. Retrieve Student Grades

------------- REPORTS AND PERFORMANCE ---------------
7. View Student Academic Report

-----------------------------------------------------
0. Exit System
=============================================================
```

The menu provides access to the current student management, grade management and academic reporting functionality.

---

## 12. Configuration and Security

The application uses environment variables to separate local database configuration from application source code.

Current security and reliability practices include:

- Keeping database configuration outside the main source code.
- Excluding `.env` from version control.
- Using parameterised SQL queries.
- Applying database constraints and validation.
- Handling application errors through custom exceptions.
- Managing database transactions.
- Separating database operations from user interaction.

Authentication, password hashing and role-based permissions are planned future improvements.

---

## 13. Testing and Code Quality

The project uses or plans to use the following development tools:

- `pytest` for automated testing.
- Ruff for Python linting and code quality.

Important areas for automated testing include:

- Student registration.
- Duplicate student handling.
- Student searching and updating.
- Grade recording.
- Grade updating.
- Invalid assessment identifiers.
- Marks exceeding assessment maximum scores.
- Duplicate assessment results.
- Test and examination weighting calculations.
- Academic report generation.
- Database transaction behaviour.

Run automated tests:

```bash
pytest
```

Run Ruff checks:

```bash
ruff check .
```

---

## 14. Future Development Roadmap

The following roadmap outlines realistic improvements that can gradually expand SPMS into a more comprehensive academic management application.

These items represent planned developments and should not be interpreted as functionality already available in the current version.

### Phase 1 — Complete and Stabilise the Existing System


- [ ] Improve academic report formatting and calculations.
- [ ] Complete assessment creation and management.
- [ ] Improve student search and record retrieval.
- [ ] Add automated tests for important application operations.
- [ ] Improve exception handling and database error messages.
- [ ] Review database transactions and connection management.

### Phase 2 — Improve Academic Management

- [ ] Add teacher registration and record management.
- [ ] Add class creation and management.
- [ ] Add subject creation and management.
- [ ] Manage teacher-to-subject assignments.
- [ ] Manage class enrolments.
- [ ] Add academic year and term management.
- [ ] Introduce assessment creation and editing through the application.
- [ ] Allow authorised users to view class and subject information.

### Phase 3 — Improve Grade Management

- [ ] Introduce bulk grade entry for an entire class.
- [ ] Allow teachers to record marks for assigned subjects.
- [ ] Improve grade correction and update workflows.
- [ ] Add grade publication status.
- [ ] Record grade modification history.
- [ ] Introduce configurable assessment policies where required.
- [ ] Improve validation of missing and incomplete marks.

### Phase 4 — Academic Reporting and Business Intelligence

- [ ] Calculate class averages.
- [ ] Calculate subject averages.
- [ ] Calculate student overall averages.
- [ ] Calculate pass and failure rates.
- [ ] Generate grade distributions.
- [ ] Identify highest- and lowest-performing students.
- [ ] Compare performance across academic terms.
- [ ] Compare academic performance across years.
- [ ] Identify students whose performance is declining.
- [ ] Introduce academic performance dashboards.
- [ ] Explore integration with Power BI for advanced reporting.

### Phase 5 — Graphical User Interface

The current application uses a command-line interface. A graphical interface is planned to improve usability and accessibility.

The proposed direction is a web application developed using Flask.

Planned improvements include:

- [ ] Professional login page.
- [ ] Dashboard with key academic statistics.
- [ ] Sidebar navigation.
- [ ] Student management pages.
- [ ] Teacher management pages.
- [ ] Class and subject management pages.
- [ ] Assessment management pages.
- [ ] Grade-entry forms.
- [ ] Academic report pages.
- [ ] Search, sorting and filtering.
- [ ] Interactive charts and visualisations.
- [ ] Responsive layout for different screen sizes.

The existing Python services, repositories and SQL Server database will be reused where practical.

### Phase 6 — Authentication and User Permissions

Introduce secure user accounts and role-based access control.

Planned user roles:

**Administrator**

- Manage student and teacher records.
- Manage classes and subjects.
- Configure academic years and terms.
- Manage application users.
- Access administrative reports.

**Teacher**

- View assigned classes and subjects.
- Manage permitted assessments.
- Record and update permitted student marks.
- View academic performance for assigned classes.

**Student**

- View personal academic results.
- View published academic reports.
- Access academic history.

**Academic Officer**

- Review academic performance reports.
- Monitor class and subject performance.
- Access academic statistics.
- Identify students who may require academic support.

Additional security improvements:

- [ ] Secure authentication.
- [ ] Password hashing.
- [ ] Role-based access control.
- [ ] Session management.
- [ ] Password reset functionality.
- [ ] Account activation and deactivation.
- [ ] Audit logging for important system operations.

### Phase 7 — Report Generation and Exporting

- [ ] Generate downloadable PDF student report cards.
- [ ] Include Test and Final Examination marks.
- [ ] Display weighted subject averages.
- [ ] Include overall academic performance.
- [ ] Generate class performance reports.
- [ ] Generate subject performance reports.
- [ ] Export reports to Excel and CSV.
- [ ] Provide printable academic summaries.

### Phase 8 — Attendance Management

- [ ] Record daily student attendance.
- [ ] Track present, absent and late students.
- [ ] Calculate attendance percentages.
- [ ] View attendance history.
- [ ] Generate attendance reports.
- [ ] Identify students with poor attendance.

### Phase 9 — Notifications and Academic Monitoring

- [ ] Notify relevant users when academic results are published.
- [ ] Introduce configurable academic performance thresholds.
- [ ] Identify students at risk of poor academic performance.
- [ ] Monitor changes in student performance.
- [ ] Generate early-warning reports.
- [ ] Provide information to support academic intervention decisions.

### Phase 10 — Deployment and Production Readiness

- [ ] Improve application configuration for deployment.
- [ ] Introduce structured application logging.
- [ ] Implement database backup and recovery procedures.
- [ ] Improve automated test coverage.
- [ ] Document deployment requirements.
- [ ] Optimise database queries and indexes where necessary.
- [ ] Package the CLI application for distribution where appropriate.
- [ ] Deploy the web application to a suitable hosting environment.

---

## 15. Current Limitations

SPMS is currently an application under development.

The current version has the following scope limitations:

- The application operates through a command-line interface.
- Teacher, class and subject administration workflows are not fully available through the application.
- Authentication and role-based access control are not yet implemented.
- Attendance management is not implemented.
- Student and academic dashboards are planned developments.
- PDF report generation is planned.
- Parent access and notification functionality are outside the current project scope.
- The 40% Test / 60% Examination policy requires consistent implementation and verification across assessment creation, grade processing and reporting.

These limitations provide direction for future development.

---

## 16. Development Approach

The project is being developed incrementally.

The development approach focuses on:

1. Designing a relational database structure.
2. Implementing database connectivity.
3. Separating application logic into modular components.
4. Implementing student and grade management.
5. Developing academic reporting functionality.
6. Testing database operations and business rules.
7. Improving application usability and reliability.
8. Expanding the system through additional academic management features.

Future changes will be introduced progressively to reduce unnecessary complexity and preserve the reliability of existing functionality.

---

## 17. Author and Project Information

**Project:** Student Performance Management System (SPMS)

**Developer:** Aobakwe Noge

**Project Type:** Personal Software Development Project

**Technical Areas:**

- Python Development
- Object-Oriented Programming
- Relational Database Design
- Microsoft SQL Server
- SQL Development
- Database Integration
- Software Architecture
- Business Intelligence
- Data Analytics

**GitHub Repository:** https://github.com/AobakweNoge7/Demo-student-management-system.

---

## 18. Project Vision

The long-term vision for SPMS is to develop a maintainable academic management platform that supports student administration, assessment management, academic reporting and performance monitoring.

By combining Python development, relational database management and business intelligence concepts, the project aims to demonstrate how software systems can help educational institutions organise academic information and make better-informed decisions.

---

*Student Performance Management System — An ongoing learning software development project.*