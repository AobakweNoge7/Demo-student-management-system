
/* ============================================================
   1. ACADEMIC YEARS
   One academic year can contain multiple terms, enrollments,
   and class-subject assignments.
   ============================================================ */
CREATE TABLE dbo.AcademicYears
(
    AcademicYearID INT IDENTITY(1,1) NOT NULL,
    YearName NVARCHAR(20) NOT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    IsCurrent BIT NOT NULL CONSTRAINT DF_AcademicYears_IsCurrent DEFAULT (0),

    CONSTRAINT PK_AcademicYears PRIMARY KEY (AcademicYearID),
    CONSTRAINT UQ_AcademicYears_YearName UNIQUE (YearName),
    CONSTRAINT CK_AcademicYears_Dates CHECK (EndDate >= StartDate)
);


/* Allow only one academic year to be marked as current. */
CREATE UNIQUE INDEX UX_AcademicYears_OnlyOneCurrent
    ON dbo.AcademicYears (IsCurrent)
    WHERE IsCurrent = 1;


/* ============================================================
   2. TERMS
   A term belongs to exactly one academic year.
   ============================================================ */
CREATE TABLE dbo.Terms
(
    TermID INT IDENTITY(1,1) NOT NULL,
    AcademicYearID INT NOT NULL,
    TermNumber TINYINT NOT NULL,
    TermName NVARCHAR(30) NOT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,

    CONSTRAINT PK_Terms PRIMARY KEY (TermID),
    CONSTRAINT FK_Terms_AcademicYears
        FOREIGN KEY (AcademicYearID)
        REFERENCES dbo.AcademicYears (AcademicYearID),
    CONSTRAINT UQ_Terms_Year_TermNumber UNIQUE (AcademicYearID, TermNumber),
    /* Candidate key used to ensure assessments use a term from the same year. */
    CONSTRAINT UQ_Terms_Term_Year UNIQUE (TermID, AcademicYearID),
    CONSTRAINT CK_Terms_TermNumber CHECK (TermNumber >= 1),
    CONSTRAINT CK_Terms_Dates CHECK (EndDate >= StartDate)
);


/* ============================================================
   3. CLASSES
   Examples: Form 1A, Form 2B, Year 1.
   ============================================================ */
CREATE TABLE dbo.Classes
(
    ClassID INT IDENTITY(1,1) NOT NULL,
    ClassName NVARCHAR(40) NOT NULL,
    GradeLevel NVARCHAR(30) NOT NULL,
    Description NVARCHAR(200) NULL,

    CONSTRAINT PK_Classes PRIMARY KEY (ClassID),
    CONSTRAINT UQ_Classes_ClassName UNIQUE (ClassName)
);


/* ============================================================
   4. STUDENTS
   AdmissionNumber is the school's unique student reference.
   ============================================================ */
CREATE TABLE dbo.Students
(
    StudentID INT IDENTITY(1,1) PRIMARY KEY,
    AdmissionNumber NVARCHAR(25) NOT NULL,
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    DateOfBirth DATE NULL,
    Email NVARCHAR(254) NULL,
    DateRegistered DATE NOT NULL
        CONSTRAINT DF_Students_DateRegistered DEFAULT (CONVERT(date, GETDATE())),
    IsActive BIT NOT NULL
        CONSTRAINT DF_Students_IsActive DEFAULT (1),
    CONSTRAINT UQ_Students_AdmissionNumber UNIQUE (AdmissionNumber),
    CONSTRAINT CK_Students_FirstName CHECK (LEN(LTRIM(RTRIM(FirstName))) > 0),
    CONSTRAINT CK_Students_LastName CHECK (LEN(LTRIM(RTRIM(LastName))) > 0)
);


/* ============================================================
   5. TEACHERS
   EmployeeNumber is the school's unique teacher reference.
   ============================================================ */
CREATE TABLE dbo.Teachers
(
    TeacherID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeNumber NVARCHAR(25) NOT NULL,
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    Email NVARCHAR(254) NULL,
    IsActive BIT NOT NULL
        CONSTRAINT DF_Teachers_IsActive DEFAULT (1),
    CONSTRAINT UQ_Teachers_EmployeeNumber UNIQUE (EmployeeNumber),
    CONSTRAINT CK_Teachers_FirstName CHECK (LEN(LTRIM(RTRIM(FirstName))) > 0),
    CONSTRAINT CK_Teachers_LastName CHECK (LEN(LTRIM(RTRIM(LastName))) > 0)
);


/* ============================================================
   6. SUBJECTS
   Examples: Mathematics, English, Computer Science.
   ============================================================ */
CREATE TABLE dbo.Subjects
(
    SubjectID INT IDENTITY(1,1) PRIMARY KEY,
    SubjectCode NVARCHAR(15) NOT NULL,
    SubjectName NVARCHAR(80) NOT NULL,
    Description NVARCHAR(250) NULL,
    IsActive BIT NOT NULL
        CONSTRAINT DF_Subjects_IsActive DEFAULT (1),
    CONSTRAINT UQ_Subjects_SubjectCode UNIQUE (SubjectCode),
    CONSTRAINT UQ_Subjects_SubjectName UNIQUE (SubjectName)
);


/* ============================================================
   7. STUDENT ENROLLMENTS
   Connects a student to a class for one academic year.
   This design allows one class enrollment per student per year.
   ============================================================ */
CREATE TABLE dbo.StudentEnrollments
(
    EnrollmentID INT IDENTITY(1,1) PRIMARY KEY,
    StudentID INT NOT NULL,
    ClassID INT NOT NULL,
    AcademicYearID INT NOT NULL,
    EnrollmentDate DATE NOT NULL
        CONSTRAINT DF_StudentEnrollments_EnrollmentDate DEFAULT (CONVERT(date, GETDATE())),
    EnrollmentStatus NVARCHAR(15) NOT NULL
        CONSTRAINT DF_StudentEnrollments_Status DEFAULT (N'Enrolled'),
    CONSTRAINT FK_StudentEnrollments_Students
        FOREIGN KEY (StudentID) REFERENCES dbo.Students (StudentID),
    CONSTRAINT FK_StudentEnrollments_Classes
        FOREIGN KEY (ClassID) REFERENCES dbo.Classes (ClassID),
    CONSTRAINT FK_StudentEnrollments_AcademicYears
        FOREIGN KEY (AcademicYearID) REFERENCES dbo.AcademicYears (AcademicYearID),
    CONSTRAINT UQ_StudentEnrollments_Student_Year
        UNIQUE (StudentID, AcademicYearID),
    /* Candidate key used by Grades to ensure class/year consistency. */
    CONSTRAINT UQ_StudentEnrollments_ID_Class_Year
        UNIQUE (EnrollmentID, ClassID, AcademicYearID),
    CONSTRAINT CK_StudentEnrollments_Status
        CHECK (EnrollmentStatus IN (N'Enrolled', N'Completed', N'Withdrawn'))
);

/* ============================================================
   8. CLASS-SUBJECT ASSIGNMENTS
   Defines which subject is taught to a class in an academic year
   and which teacher is responsible for it.
   ============================================================ */
CREATE TABLE dbo.ClassSubjectAssignments
(
    ClassSubjectAssignmentID INT IDENTITY(1,1) PRIMARY KEY,
    ClassID INT NOT NULL,
    SubjectID INT NOT NULL,
    TeacherID INT NOT NULL,
    AcademicYearID INT NOT NULL,
    CONSTRAINT FK_ClassSubjectAssignments_Classes
        FOREIGN KEY (ClassID) REFERENCES dbo.Classes (ClassID),
    CONSTRAINT FK_ClassSubjectAssignments_Subjects
        FOREIGN KEY (SubjectID) REFERENCES dbo.Subjects (SubjectID),
    CONSTRAINT FK_ClassSubjectAssignments_Teachers
        FOREIGN KEY (TeacherID) REFERENCES dbo.Teachers (TeacherID),
    CONSTRAINT FK_ClassSubjectAssignments_AcademicYears
        FOREIGN KEY (AcademicYearID) REFERENCES dbo.AcademicYears (AcademicYearID),
    CONSTRAINT UQ_ClassSubjectAssignments_Class_Subject_Year
        UNIQUE (ClassID, SubjectID, AcademicYearID),
    /* Candidate key used by Assessments to ensure class/year consistency. */
    CONSTRAINT UQ_ClassSubjectAssignments_ID_Class_Year
        UNIQUE (ClassSubjectAssignmentID, ClassID, AcademicYearID)
);


/* ============================================================
   9. ASSESSMENTS
   An assessment belongs to a class-subject assignment and a term.
   MaxScore is the raw maximum mark (e.g. 40).
   WeightPercentage is the assessment's contribution to the
   subject result for that term (e.g. 20.00%).
   ============================================================ */
CREATE TABLE dbo.Assessments
(
    AssessmentID INT IDENTITY(1,1) PRIMARY KEY,
    ClassSubjectAssignmentID INT NOT NULL,
    ClassID INT NOT NULL,
    AcademicYearID INT NOT NULL,
    TermID INT NOT NULL,
    AssessmentName NVARCHAR(100) NOT NULL,
    AssessmentType NVARCHAR(20) NOT NULL,
    MaxScore DECIMAL(8,2) NOT NULL,
    WeightPercentage DECIMAL(5,2) NOT NULL,
    AssessmentDate DATE NULL,
    CreatedAt DATETIME2(0) NOT NULL
        CONSTRAINT DF_Assessments_CreatedAt DEFAULT (SYSDATETIME()),
    CONSTRAINT FK_Assessments_ClassSubjectAssignment
        FOREIGN KEY (ClassSubjectAssignmentID, ClassID, AcademicYearID)
        REFERENCES dbo.ClassSubjectAssignments
            (ClassSubjectAssignmentID, ClassID, AcademicYearID),
    CONSTRAINT FK_Assessments_Term_Year
        FOREIGN KEY (TermID, AcademicYearID)
        REFERENCES dbo.Terms (TermID, AcademicYearID),
    CONSTRAINT UQ_Assessments_Assignment_Term_Name
        UNIQUE (ClassSubjectAssignmentID, TermID, AssessmentName),
    /* Candidate key used by Grades to ensure class/year consistency. */
    CONSTRAINT UQ_Assessments_ID_Class_Year
        UNIQUE (AssessmentID, ClassID, AcademicYearID),
    CONSTRAINT CK_Assessments_Type
        CHECK (AssessmentType IN (N'Assignment', N'Test', N'Examination', N'Project', N'Other')),
    CONSTRAINT CK_Assessments_MaxScore CHECK (MaxScore > 0),
    CONSTRAINT CK_Assessments_Weight
        CHECK (WeightPercentage > 0 AND WeightPercentage <= 100)
);

/* Keep the total assessment weighting for a class, subject and term
   at or below 100%. The application should also check that it reaches
   100% before producing a final weighted result. */
CREATE TRIGGER trg_Assessments_ValidateTotalWeight
ON dbo.Assessments
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS
    (
        SELECT a.ClassSubjectAssignmentID, a.TermID
        FROM dbo.Assessments AS a
        INNER JOIN
        (
            SELECT DISTINCT ClassSubjectAssignmentID, TermID
            FROM inserted
        ) AS changed
            ON changed.ClassSubjectAssignmentID = a.ClassSubjectAssignmentID
           AND changed.TermID = a.TermID
        GROUP BY a.ClassSubjectAssignmentID, a.TermID
        HAVING SUM(a.WeightPercentage) > 100.00
    )
    BEGIN
        THROW 50002, 'Total assessment weighting for a subject and term cannot exceed 100%.', 1;
    END;
END;


/* ============================================================
   10. GRADES
   One grade per student enrollment per assessment.
   ScoreObtained stores the raw mark, not a percentage.
   Composite foreign keys ensure the student enrollment and
   assessment belong to the same class and academic year.
   ============================================================ */
CREATE TABLE dbo.Grades
(
    GradeID INT IDENTITY(1,1) PRIMARY KEY,
    AssessmentID INT NOT NULL,
    EnrollmentID INT NOT NULL,
    ClassID INT NOT NULL,
    AcademicYearID INT NOT NULL,
    ScoreObtained DECIMAL(8,2) NOT NULL,
    Feedback NVARCHAR(500) NULL,
    RecordedAt DATETIME2(0) NOT NULL
        CONSTRAINT DF_Grades_RecordedAt DEFAULT (SYSDATETIME()),
    CONSTRAINT FK_Grades_Assessment_Class_Year
        FOREIGN KEY (AssessmentID, ClassID, AcademicYearID)
        REFERENCES dbo.Assessments (AssessmentID, ClassID, AcademicYearID),
    CONSTRAINT FK_Grades_Enrollment_Class_Year
        FOREIGN KEY (EnrollmentID, ClassID, AcademicYearID)
        REFERENCES dbo.StudentEnrollments (EnrollmentID, ClassID, AcademicYearID),
    CONSTRAINT UQ_Grades_Assessment_Enrollment
        UNIQUE (AssessmentID, EnrollmentID),
    CONSTRAINT CK_Grades_Score_NonNegative CHECK (ScoreObtained >= 0)
);

/* ============================================================
   11. VALIDATE RAW MARKS AGAINST THE ASSESSMENT MAXIMUM
   A normal CHECK constraint cannot compare a Grades value with
   MaxScore in another table, so this trigger enforces that rule.
   ============================================================ */
CREATE TRIGGER trg_Grades_ValidateMaximumScore
ON dbo.Grades
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS
    (
        SELECT 1
        FROM inserted AS i
        INNER JOIN dbo.Assessments AS a
            ON a.AssessmentID = i.AssessmentID
        WHERE i.ScoreObtained > a.MaxScore
    )
    BEGIN
        THROW 50001, 'Score obtained cannot be greater than the assessment maximum score.', 1;
    END;
END;


/* Also prevent MaxScore from being reduced below a mark already recorded. */
CREATE TRIGGER trg_Assessments_ValidateUpdatedMaximumScore
ON dbo.Assessments
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS
    (
        SELECT 1
        FROM inserted AS i
        INNER JOIN dbo.Grades AS g
            ON g.AssessmentID = i.AssessmentID
        WHERE g.ScoreObtained > i.MaxScore
    )
    BEGIN
        THROW 50003, 'Assessment maximum score cannot be reduced below a grade already recorded.', 1;
    END;
END;

/* ============================================================
   12. INDEXES FOR COMMON LOOKUPS AND REPORTS
   Primary keys and UNIQUE constraints already create indexes.
   These indexes support common filtering/join operations.
   ============================================================ */
CREATE INDEX IX_StudentEnrollments_Class_Year
    ON dbo.StudentEnrollments (ClassID, AcademicYearID);


CREATE INDEX IX_ClassSubjectAssignments_Subject_Year
    ON dbo.ClassSubjectAssignments (SubjectID, AcademicYearID);


CREATE INDEX IX_Assessments_Term_Assignment
    ON dbo.Assessments (TermID, ClassSubjectAssignmentID);


CREATE INDEX IX_Grades_Enrollment
    ON dbo.Grades (EnrollmentID);


/* ============================================================
   13. REPORTING VIEW
   Provides student, class, subject, term and assessment result
   details, including the mark expressed as a percentage.
   ============================================================ */
CREATE VIEW vw_StudentAssessmentResults
AS
SELECT
    s.StudentID,
    s.AdmissionNumber,
    s.FirstName,
    s.LastName,
    c.ClassName,
    ay.YearName,
    t.TermName,
    sub.SubjectCode,
    sub.SubjectName,
    a.AssessmentName,
    a.AssessmentType,
    g.ScoreObtained,
    a.MaxScore,
    a.WeightPercentage,
    CAST((g.ScoreObtained / a.MaxScore) * 100.0 AS DECIMAL(6,2)) AS ScorePercentage,
    g.RecordedAt
FROM dbo.Grades AS g
INNER JOIN dbo.StudentEnrollments AS se
    ON se.EnrollmentID = g.EnrollmentID
INNER JOIN dbo.Students AS s
    ON s.StudentID = se.StudentID
INNER JOIN dbo.Classes AS c
    ON c.ClassID = se.ClassID
INNER JOIN dbo.AcademicYears AS ay
    ON ay.AcademicYearID = se.AcademicYearID
INNER JOIN dbo.Assessments AS a
    ON a.AssessmentID = g.AssessmentID
INNER JOIN dbo.Terms AS t
    ON t.TermID = a.TermID
INNER JOIN dbo.ClassSubjectAssignments AS csa
    ON csa.ClassSubjectAssignmentID = a.ClassSubjectAssignmentID
INNER JOIN dbo.Subjects AS sub
    ON sub.SubjectID = csa.SubjectID;

    /* ============================================================
   14. QUICK CHECKS
   These queries should return the created tables and view.
   ============================================================ */
SELECT name AS TableName
FROM sys.tables
ORDER BY name;


SELECT name AS ViewName
FROM sys.views
ORDER BY name;


PRINT 'STUDENT MANAGEMENT database objects created successfully.';

 /* ============================================================
   15. CHANGE MARK WEIGHTS
   FROM 100% TO 40% TEST AND 60% EXAMINATION
   ============================================================ */

SET XACT_ABORT ON;

BEGIN TRY
    BEGIN TRANSACTION;

    -- Change the existing Test from 100% to 40%.
    UPDATE dbo.Assessments
    SET WeightPercentage = 40.00
    WHERE ClassSubjectAssignmentID = 1
      AND TermID = 1
      AND AssessmentName = N'DEMO Test 1'
      AND AssessmentType = N'Test';

    IF @@ROWCOUNT <> 1
        THROW 50010, 'Expected exactly one existing Test assessment.', 1;

    -- Create the Final Examination if it does not exist.
    IF NOT EXISTS (
        SELECT 1
        FROM dbo.Assessments
        WHERE ClassSubjectAssignmentID = 1
          AND TermID = 1
          AND AssessmentType = N'Examination'
    )
    BEGIN
        INSERT INTO dbo.Assessments
        (
            ClassSubjectAssignmentID,
            ClassID,
            AcademicYearID,
            TermID,
            AssessmentName,
            AssessmentType,
            MaxScore,
            WeightPercentage
        )
        SELECT
            ClassSubjectAssignmentID,
            ClassID,
            AcademicYearID,
            TermID,
            N'DEMO Final Examination',
            N'Examination',
            100.00,
            60.00
        FROM dbo.Assessments
        WHERE ClassSubjectAssignmentID = 1
          AND TermID = 1
          AND AssessmentName = N'DEMO Test 1'
          AND AssessmentType = N'Test';
    END;

    COMMIT TRANSACTION;

    PRINT 'Assessment configuration updated successfully.';

END TRY
BEGIN CATCH

    IF @@TRANCOUNT > 0
        ROLLBACK TRANSACTION;

    THROW;

END CATCH;


