from GradingStudents import average


class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
stud1 = Student("Tina", 23498936)
print(stud1.name)
print(stud1.student_id)
def add_grade(self, subject_marks):
     sub1 = int(input("Enter marks for subject 1: "))
     sub2 = int(input("Enter marks for subject 2: "))
     sub3 = int(input("Enter marks for subject 3: "))
     sub4 = int(input("Enter marks for subject 4: "))
     sub5 = int(input("Enter marks for subject 5: "))
     subject_marks += (sub1, sub2, sub3, sub4, sub5)
     return subject_marks
def average(self, subject_marks):
     average = sum(subject_marks) / 5
     return average
def get_grade(self,):
        if average >= 80 and average <=100:
            print ("Grade A")
        elif average >= 70 and average <=79:
            print ("Grade B")
        elif average >= 60 and average <=69:
            print ("Grade C")
        elif average >= 50 and average <=59:
            print ("Grade D")
        else:
            print ("Grade E")




