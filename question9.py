'''
Author: Julie Drogsvold
Date: 2 July 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 Discussion question 9
'''


class Student:
    def __init__(self, name, id_number, gpa, phone, email):
        '''
        Define a class called Student. Each Student object has the 
        following instance variables: name, id_number, gpa, phone, and 
        email.  They are all strings
        '''


        self.name = name
        self.id_number = id_number  # ID number as a string
        self.gpa = gpa # GPA as a string
        self.phone = phone # Phone number as a string
        self.email = email # Email as a string

    def __repr__(self):

        '''
        Write a repr (3 pts) so that a Student object prints like this:
        '''

        return f"Name: {self.name}\nID: {self.id_number}\nGPA: {self.gpa}\nPhone Number: {self.phone}\nEmail: {self.email}" # Student information formatted as a string, AI assisted

    def student_dict(self):

        '''
        Write an instance method called student_dict (3 pts) that takes 
        no arguments and returns a dictionary that maps the student's 
        name to a list containing his/her student information.  The 
        list will have the order id_number, gpa, phone, email.
        '''

        return {self.name: [self.id_number, self.gpa, self.phone, self.email]}  # Student information as a dictionary, AI assisted


