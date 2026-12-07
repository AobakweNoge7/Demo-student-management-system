import pyodbc
print(pyodbc.drivers())

# Custom Exceptions Classes
#All inherite from GradebookError
class GradebookError(Exception):
    pass

class StudentNotFoundError(GradebookError):
    pass

class InvalidGradeError(GradebookError):
    pass

class DuplicateStudentError(GradebookError):
    pass


# STUDENT CLASS
class Student:
    """"Represent one student and the grades recorded for that student"""
    def __init__(self, name, grades=None):
        name=str(name).strip() #convert to string and remove spaces
        self.name=name.title()
        self.grades={}

        #if grades were supplied, add them one by one in the empty dictionary
        if grades is not None:
            for subject,grade in grades.items():
                self.add_grade(subject,grade)

    def add_grade(self, subject, grade):
        """Add or replace subject grade after validating it"""
        subject=str(subject).strip().title() #standardise the subject name and capitalise

        if subject=="" or subject.isdigit(): #reject empty or purely numeric names
            print("Invalid subject name")
            return

        try: #make sure grade is a whole number
            grade=int(grade)
        except (ValueError, TypeError):
            raise InvalidGradeError("Grade must be a whole number between 0 and 100")

        if not 0 <=grade<=100:
            raise InvalidGradeError("Grade must be between 0 and 100")

        self.grades[subject]=grade
        print(f"{subject} grade recorded successfully.")


    def calculate_average(self):
        """
        CALCULATE AVERAGE STUDENT GRADES
        Return:
              The Average ,or 0 when Grades are empty
        """
        if not self.grades:  # if dictionary is empty return 0 to prevent zero division error
            return 0
        return sum(self.grades.values()) / len(self.grades) #sum of all grades divided by the number of subjects

    def display_student(self):
        """
        DISPLAY A STUDENT'S NAME, GRADES AND AVERAGE
        """
        print("\n------STUDENT REPORT------")
        print("Student Name:", self.name)
        if self.grades: #print each subject with its grade
            for subject,grade in self.grades.items():
                print(f"{subject}:{grade}")
        else:
            print("Grades: No Grades Entered")
        print(f"Average: {self.calculate_average():.1f}")  # Display average rounded to one decimal place


#Class Gradebook
class Gradebook:
    """Manage the collection of student objects and subject definitions"""
    def __init__(self,subjects=None):
        self.subjects=[] #empty list of subjects
        self.students={} #dictionary

        #clean and store subjects
        if subjects is not None:
            for subject in subjects:
                subject=str(subject).strip().title()

                if subject !="" and not subject.isdigit():
                    if subject.lower() not in [item.lower() for item in self.subjects]:
                        self.subjects.append(subject)
#ADD/REMOVE/SEARCH
    def add_student(self, student):
        """
        ADD A NEW STUDENT AND COLLECT GRADE FOR EVERY SUBJECT
        STORE THE STUDENT NAME AND GRADES IN MAIN GRADEBOOK DICTIONARY
        PREVENT DUPLICATE NAMES
        """
        print("\n-------ADD STUDENT-------")
        #only real student objects are allowed
        if not isinstance(student, Student):
            raise TypeError("Only Student can be added")


        name_key=student.name.lower() #lowercase name is == name that is capitalised

        if name_key in self.students:
            raise DuplicateStudentError(f"Student '{student.name}' already exists")

        self.students[name_key]=student
        print("Student added successfully")

    def remove_student(self, name):
        """ Remove a student from the grade book"""

        name_key=str(name).strip().lower()
        if name_key not in self.students:
            raise StudentNotFoundError(
                f"Student '{name}'was not found"
            )
        del self.students[name_key] #delete the student's record
        print("Student removed successfully")
        return True


    def search_student(self,name):
        """
        SEARCH FOR STUDENT USING NAME AND SURNAME
        ALLOW THE USER TO TRY AGAIN IF STUDENT NAME IS NOT FOUND

        Return:
              The Students information or None if student is not in Gradebook
        """
        name_key = str(name).strip().lower()
        if name_key in self.students:
            return self.students[name_key]
        return None

    def sort_average(self, descending=True):
        """Sort the students grade by average"""

        students=list(self.students.values())
        n=len(students)

       #Bubble sort: repeatedly compare neighbours and swap if out of order
        for i in range(n-1):
            swapped=False #tracks whether this pass changed anything

            for j in range(n-1-i):
                first_average=students[j].calculate_average()
                second_average=students[j + 1].calculate_average()

                #decide the wap rule based on the requested order
                if descending:
                    should_swap=first_average<second_average
                else:
                    should_swap=first_average>second_average

                if should_swap:
                    students[j], students[j+1]=(students[j + 1],students[j])
                    swapped=True
            if not swapped: #no swap in a full pass means the list is already sorted
                break
        return students


    def display_summary(self):
        """Display all students and their reports"""
        if not self.students:
            print("No students found")
            return
        print( "\n------------------------------------------------------GRADEBOOK SUMMARY------------------------------------------------------------------")

        for students in self.students.values(): #show the full report for every student
            students.display_student()

    def display_sorted_students(self, students):
        """Display students sorted in order"""
        if not students:
            print("No students to display")
            return

        for student in students:
            student.display_student()

    def display_subject_grades(self,subject):
        """Display all subject grades with highest and lowest mark"""

        actual_subject=None #find the subject ignoring case

        for item in self.subjects:
            if item.lower()==subject.strip().lower():
               actual_subject=item
               break

        if actual_subject is None:
            print("Subject not found")
            return

        if not self.students:
            print("No students found")
            return

        subject_grades=[] #collect grades

        print(f"\n-----------GRADES FOR {subject.upper()}-----------\n")

        for student in self.students.values():
            if actual_subject in student.grades:
                grade=student.grades[actual_subject]
                print(f"{student.name}:{grade}")
                subject_grades.append(grade)
            else:
                print(f"{student.name}:No Grades entered")

        if subject_grades:
            print("Highest Grade:", max(subject_grades))
            print("Lowest Grade:", min(subject_grades))
        else:
            print("No grades available for this subject")

#INPUT VALIDATION
def get_valid_number(message,minimum):
    """
        ASK THE USER TO ENTER A WHOLE NUMBER THAT IS GREATER OR EQUAL
        TO THE SPECIFIED MINIMUM.
        REPEATS UNTIL THE USER ENTERS A VALID NUMBER.

    Return:
           Valid Number whole number >= minimum
    """
    while True:
            number=input(message) #Convert input to an integer

            if number .isdigit(): #ensure inly digits are entered
                number=int(number)

                if number >= minimum: #check if number meets the minimum
                  return number #return valid number

            print(f"Enter a number that is atleast{minimum}, ")

def get_valid_grade(Subject):
    """
    ASK USER TO ENTER GRADE FOR EACH SUBJECT
    ACCEPTS ONLY WHOLE NUMBER GRADES BETWEEN 0 AND 100

    Return:
        GRADE BETWEEN 0 AND 100
    """
    while True:
        try:
            grade=int(input(f"Enter {Subject} Grade:").strip())



            if 0 <= grade <= 100:  # validate grades to allow grades between 0 and 100
                return grade
            print("Invalid Grade.Grade must be between 0 and 100")

        except ValueError:
            print("Invalid input. Please enter a whole number")

def enter_Subjects():
    """
    ASKS THE USER FOR NUMBER OF SUBJECTS USING THE Get_Valid_number Function.
    ASKS THE USER TO ENTER SUBJECTS FOR THE GRADEBOOK ACCORDING TO THE NUMBER OF SUBJECTS.
    PREVENTS EMPTY SUBJECT NAMES AND DUPLICATE NAMES.

    Return:
           List of valid Subjects
    """
    subjects=[] #list of subjects in the gradebook

    #Get the number of subjects allowing a minimum of 1
    Number_Of_Subjects=get_valid_number("Enter Number of Subjects:",1)

     #keep asking until the required number of vlid subjects is collected
    while len(subjects) < Number_Of_Subjects:
        subject=input("Enter Subject:").strip().title()

        if subject=="" or subject .isdigit():
            print("Subject cannot be empty or numeric")

        elif subject.lower() in [item.lower() for item in subjects]: #case sensitive duplicate check
            print("Subject Already Exists")

        else:
            subjects.append(subject)
            print("Subject added successfully")
    return subjects


def Student_Names():
    """
    ASK THE USER FOR STUDENTS'S FULL NAME AND SURNAME.
    REJECTS EMPTY NAMES AND RETURNS THE FULL NAMES AS ONE STRING

    Return:
          Full name(First Name + Surname)
    """
    while True:
       First_name=input("Enter First Name:").strip()  # ask for student name
       Surname=input("Enter Surname:") .strip()

       #valid name has only letters, hyphens, apostrophens or spaces and contain atleast one letter
       valid_first=(
           all(char.isalpha() or char in "-' " for char in First_name)
           and any(char.isalpha() for char in First_name)
       )

       valid_surname=(
           all(char.isalpha() or char in "-' " for char in Surname)
           and any(char.isalpha() for char in Surname)
       )

       if valid_first and valid_surname:
          return f"{First_name.title()} {Surname.title()}"

       print("Invalid Name,First Name and Surname cannot be empty or Numeric")

#STUDENT MANAGEMENT FUNCTIONS
def add_student_interaction(gradebook):
    """Collect student interaction and add student"""
    print("\n-------ADD STUDENT-------")
    name= Student_Names()

    #stop early if student already exists
    if gradebook.search_student(name) is not None:
        print("Student Already Exists")
        return

    grades={}

    #ask for grade in every subject defined for this gradebook
    for subject in gradebook.subjects:
        grades[subject]=get_valid_grade(subject)

    student=Student(name,grades)

    try: #catch errors so program does not crash
      gradebook.add_student(student)
    except(DuplicateStudentError, TypeError) as error:
        print("Error:", error)

def update_student_interaction(gradebook):
    """Search for student and update student"""

    name = Student_Names()
    student=gradebook.search_student(name)

    if student is None:
        print("Student does not exist")
        return

    print("Available subjects:" ",".join(gradebook.subjects))

    while True: #keep asking until user types subject that exists
        subject = input("Enter Subject:").strip()
        actual_subject=None

        for item in gradebook.subjects:
            if item.lower() == subject.lower():
                actual_subject = item
                break

        if actual_subject is None:
            print("Subject not found. Please try again")
        else:
            break

    #get valid grade and replace the old grade for that subject
    grade=get_valid_grade(actual_subject)
    student.add_grade(actual_subject,grade)

def remove_student_interaction(gradebook):
    """Collect student name and remove student record"""
    print("\n------REMOVE STUDENT------")
    name = Student_Names()

    try: #catch the error instead of program crash
       gradebook.remove_student(name)

    except StudentNotFoundError as error:
        print("Error:", error)

def search_student_interaction(gradebook):
    """Search for student and display student report"""
    name = Student_Names()
    student=gradebook.search_student(name)

    if student is not None:
        print("Student Found")
        student.display_student()
    else:
        print("Student not found")

#MENU
def display_menu():
    """
    DISPLAY AVAILABLE GRADEBOOK OPERATIONS
   """
    print("\n-------GRADEBOOK MENU------")
    print("1. Student  Report")
    print("2. Add New Student")
    print("3. Update Student Grades")
    print("4. Remove Student")
    print("5. Subject-Specific Grades")
    print("6. Search Students")
    print("7. Gradebook Summary Table")
    print("8. Sort Students by Average")
    print("9. Exit")

#main program
def main():
    """Run the program"""

    #step 1: set up subjects and create the gradebook
    subjects=enter_Subjects()
    gradebook=Gradebook(subjects)
    #step2: optionally enter some students intially
    Number_Of_Students=get_valid_number(
        "Enter Number of Students:",0
    )

    for learner in range(Number_Of_Students):
        add_student_interaction(gradebook)

    #step3: menu loop, runs until user chooses to exit
    while True:
        display_menu()
        Option=input("Enter Choice:").strip()
        if Option == "1":
            search_student_interaction(gradebook)

        elif Option == "2":
            add_student_interaction(gradebook)

        elif Option == "3":
          update_student_interaction(gradebook)

        elif Option == "4":
            remove_student_interaction(gradebook)

        elif Option == "5":
            subject=input("Enter Subject:").strip().title()
            gradebook.display_subject_grades(subject)

        elif Option == "6":
            search_student_interaction(gradebook)

        elif Option == "7":
           gradebook.display_summary()

        elif Option == "8":
            sorted_students=gradebook.sort_average()
            print("\n-------STUDENTS SORTED-------")
            gradebook.display_sorted_students(sorted_students)


        elif Option == "9":
            print("Exiting Gradebook......")
            break

        else:  # handle any menu selection that is not between 1 and 8 by displaying invalid option
            print("Invalid Option.")
            continue

            # After an operation ask user if they want to return to menu or exit system
        Choice = (input(
            "\nType 'Return' to go back to the menu "
            "or 'Exit' to quit:"
        ).strip().lower())

        while Choice not in ["return", "exit"]:  # keep asking if user types invalid choice
            print("Invalid Choice. Please type Return or Exit")

            Choice = input(  # ask again and store the new answer
                "Type 'Return' to go back to the menu "
                "or 'Exit' to quit:"
            ).strip().lower()
        if Choice == "exit":  # if user types exit ,stop the program
            print("Exiting Gradebook......")
            break


# to start the program
if __name__ == "__main__":
    main()



















