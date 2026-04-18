class University:
    def __init__(self, name):
        self.name = name
        self.faculties = []

    def add_faculty(self, faculty):
        self.faculties.append(faculty)

class Faculty:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.courses = []

    def add_student(self, student):
        self.students.append(student)

    def add_course(self, course):
        self.courses.append(course)

class Student:
    def __init__(self, name, id):
        self.name = name
        self.id = id
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

class Course:
    def __init__(self, name, code):
        self.name = name
        self.code = code
        self.exams = []

    def add_exam(self, exam):
        self.exams.append(exam)

class Exam:
    def __init__(self, date, score):
        self.date = date
        self.score = score

class UniversitySystem:
    def __init__(self):
        self.universities = []

    def add_university(self, university):
        self.universities.append(university)

    def display_universities(self):
        for university in self.universities:
            print(university.name)
            for faculty in university.faculties:
                print(f"  {faculty.name}")
                for student in faculty.students:
                    print(f"    {student.name}")
                    for course in student.courses:
                        print(f"      {course.name}")
                        for exam in course.exams:
                            print(f"        {exam.date} - {exam.score}")

university_system = UniversitySystem()
university = University("Example University")
faculty = Faculty("Example Faculty")
student = Student("John Doe", "12345")
course = Course("Example Course", "EC123")
exam = Exam("2022-01-01", 90)
course.add_exam(exam)
student.add_course(course)
faculty.add_student(student)
faculty.add_course(course)
university.add_faculty(faculty)
university_system.add_university(university)
university_system.display_universities()