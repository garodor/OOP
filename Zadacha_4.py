# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 14:25:01 2025

@author: User
"""

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"

    def mean_grade(self):
        if len(self.grades) != 0:
            lst_grades = [grade for values in self.grades.values() for grade in values]
            mean = sum(lst_grades)/len(lst_grades)
        else:
            mean = 0
        return mean

    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.mean_grade()}\n"
            f"Курсы в процессе изучения: {self.courses_in_progress}\n"
            f"Завершенные курсы: {self.finished_courses}"
        )


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Reviewer(Mentor):
    # унаследует конструктор с self.name, self.surname, self.courses_attached
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"
    
    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}"
        )

class Lecturer(Mentor):
    def __init__(self, name, surname): 
        super().__init__(name, surname) # унаследует конструктор с self.name, self.surname, self.courses_attached
        self.grades = {} #но добавит оценки
        
    def mean_grade(self):
        if len(self.grades) != 0:
            lst_grades = [grade for values in self.grades.values() for grade in values]
            mean = sum(lst_grades)/len(lst_grades)
        else:
            mean = 0
        return mean

    def __str__(self):
        return (
        f"Имя: {self.name}\n"
        f"Фамилия: {self.surname}\n"
        f"Средняя оценка за лекции: {self.mean_grade()}"
    ) 

some_lecturer1 = Lecturer('Иван', 'Иванов')
some_reviewer1 = Reviewer('Петр', 'Петров')
some_student1 = Student('Лена', 'Васюткина', 'Ж')
some_lecturer1.courses_attached += ['Python', 'Java', 'C++']
some_reviewer1.courses_attached += ['Python', 'Java', 'C++']
some_student1.courses_in_progress += ['Python', 'Java', 'C++']
some_student1.rate_lecture(some_lecturer1, 'Python', 1)
some_student1.rate_lecture(some_lecturer1, 'Java', 2)
some_reviewer1.rate_hw(some_student1, 'Python', 3)
some_reviewer1.rate_hw(some_student1, 'Java', 4)

print(some_student1)
print(some_lecturer1)
print(some_reviewer1)

some_lecturer2 = Lecturer('Федор', 'Федоров')
some_reviewer2 = Reviewer('Павел', 'Павлов')
some_student2 = Student('Кристина', 'Филлипова', 'Ж')
some_lecturer2.courses_attached += ['Python', 'Java', 'C++']
some_reviewer2.courses_attached += ['Python', 'Java', 'C++']
some_student2.courses_in_progress += ['Python', 'Java', 'C++']
some_student2.rate_lecture(some_lecturer2, 'Python', 5)
some_student2.rate_lecture(some_lecturer2, 'Java', 6)
some_reviewer2.rate_hw(some_student2, 'Python', 7)
some_reviewer2.rate_hw(some_student2, 'Java', 8)

print(some_student2)
print(some_lecturer2)
print(some_reviewer2)

def mean_mark_for_hw(course, student_lst): #[some_student1, some_student2]
    marks = []
    for student in student_lst: 
        marks += student.grades[course]
    return sum(marks)/len(marks)


print(mean_mark_for_hw("Python", [some_student1, some_student2]))

def mean_mark_for_lecture(course, lecturer_lst): 
    marks = []
    for lecturer in lecturer_lst: 
        marks += lecturer.grades[course]
    return sum(marks)/len(marks)

print(mean_mark_for_hw("Python", [some_lecturer1, some_lecturer2]))