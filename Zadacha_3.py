# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 14:21:49 2025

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

    def __eq__(self, other):
        return self.mean_grade() == other.mean_grade()


some_lecturer = Lecturer('Some', 'Buddy')
some_reviewer = Reviewer('Some', 'Buddy')
some_student = Student('Ruoy', 'Eman', 'Ж')

# print(some_lecturer)
# print(some_reviewer)
# print(some_student)

some_student.courses_in_progress += ['Python'] #Проверяю, что будет, если поставить оценку
some_reviewer.courses_attached += ['Python']
some_lecturer.courses_attached += ['Python']

some_student.rate_lecture(some_lecturer, 'Python', 7)
some_reviewer.rate_hw(some_student, 'Python', 7)
print(some_lecturer) #работает, ср. оценка изменилась
print(some_student)

print(some_lecturer == some_student)