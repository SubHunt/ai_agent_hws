# Tests
class Person:
    def __init__(self, id):
        self.id = id


some_person = Person(100)
print(some_person.__dict__)
some_person.__dict__['age'] = 30
print(some_person.__dict__)
print(some_person.age + len(some_person.__dict__))


class Income:
    def __init__(self, id_):
        self.id_ = id_
        id_ = 100


income_1 = Income(1000)
print(income_1.id_)

# Квизы
print('Квизы')


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_course(self, name_course):
        self.finished_courses.append(name_course)
        print(f' Курс {name_course} добавлен как пройденный')


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        # print(student.grades, 1, course, student.__dict__, grade)
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
                # print(student.grades, 2)
            else:
                student.grades[course] = [grade]
                # print(student.grades, 3)
        else:
            return 'ERROR!!!'


class Lector(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)


some_student = Student('Sergey', 'Matofonov', 'male')
# some_student.finished_courses += ['Git']
some_student.courses_in_progress += ['OOP']
# some_student.grades['Git'] = [5, 5, 5, 5]
# some_student.grades['OOP'] = [5]
# print(some_student.name)
# print(some_student.finished_courses)
# print(some_student.grades['Git'])

# print(some_student.grades['OOP'])
# some_student.add_course('Python')
# print(some_student.finished_courses)
# print(some_student.courses_in_progress)
# print(some_student.grades)

teacher = Mentor('Some', 'Body')
teacher.courses_attached += ['OOP']
# print(teacher.name)
# print(teacher.courses_attached)

teacher.rate_hw(some_student, 'OOP', 10)
teacher.rate_hw(some_student, 'OOP', 10)
teacher.rate_hw(some_student, 'OOP', 9)

# teacher.rate_hw(some_student, 'Python', 10)
# teacher.rate_hw(some_student, 'Git', 10)
# teacher.rate_hw(some_student, 'OOP', 10)

print(some_student.grades)
lecturer = Lector('Иван', 'Иванов')
reviewer = Reviewer('Петр', 'Петров')
print(isinstance(some_student, Student), isinstance(teacher, Mentor),
      isinstance(lecturer, Lector), isinstance(reviewer, Reviewer))
print(lecturer.name, lecturer.surname, reviewer.name, reviewer.surname)
print(lecturer.courses_attached, reviewer.courses_attached)
