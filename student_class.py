class Student:
    def __init__(self,name,):
        self.name=name
        self.grades=[]
    def add_grade(self,grade):
        self.grades.append(grade)
    def view_grades(self):
        print("Student:",self.name)
        print("Grades:",self.grades)

student=Student("Alice")
student.add_grade(85)
student.add_grade(95)
student.add_grade(70)
student.view_grades()