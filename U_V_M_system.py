
class Person:
    total_people = 0   

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.total_people += 1

    def introduce(self):
        return f"Hi, I am {self.name}, {self.age} years old."

    @classmethod
    def get_total_people(cls):
        return f"Total people created: {cls.total_people}"



class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self.course_list = []
        self.__gpa = 0.0  

    def enroll_course(self, course):
        self.course_list.append(course)

    def show_courses(self):
        return f"Courses enrolled: {', '.join(self.course_list)}" if self.course_list else "No courses enrolled."

    @property
    def gpa(self):
        return self.__gpa

    @gpa.setter
    def gpa(self, value):
        if 0 <= value <= 4.0:
            self.__gpa = value
        else:
            raise ValueError("GPA must be between 0 and 4.0")

  
    @staticmethod
    def is_valid_id(student_id):
        return student_id.startswith("S-")


class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

   
    def introduce(self):
        return f"I am Professor {self.name}, Teaching {self.subject}."



class GraduateStudent(Student):
    def __init__(self, name, age, student_id, thesis_title):
        super().__init__(name, age, student_id)
        self.thesis_title = thesis_title

    def show_thesis(self):
        return f"My thesis title is: {self.thesis_title}"



def display_role(person):
    if isinstance(person, Student):
        return f"{person.name} is a Student with ID {person.student_id}."
    elif isinstance(person, Teacher):
        return f"{person.name} is a Teacher of {person.subject}."
    else:
        return f"{person.name} is a Person."



p1 = Person("Hassan", 40)
s1 = Student("Emran", 20, "S-101")
t1 = Teacher("Dr.Jahid", 50, "T-500", "Mathematics")
g1 = GraduateStudent("Emrul Hossain", 25, "S-202", "Data Science")


print(p1.introduce())
print(s1.introduce())
print(t1.introduce())


s1.enroll_course("Python")
s1.enroll_course("Web Development")
print(s1.show_courses())


s1.gpa = 3.8
print(f"{s1.name}'s GPA: {s1.gpa}")


print(g1.show_thesis())


print(display_role(s1))
print(display_role(t1))

print(Person.get_total_people())


print("Valid ID?", Student.is_valid_id("S-999"))
print("Valid ID?", Student.is_valid_id("X-123"))