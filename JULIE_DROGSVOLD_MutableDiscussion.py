'''
Author: Julie Drogsvold
Date: 8 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 
'''



def load_grade_book(fname):
    '''
    Function with one argument will use data from a csv file
    to create a list.
    First value is a student ID
    followed by a list of grades. 
    Build and return a dictionary from the file that maps student id's (strings)
    to a list of grades (floats).'''

    grade_book = {} # Initialize an empty dictionary to hold the grade book

    for line in open(fname):  
        line = line.strip().split(',') # Read each line, strip whitespace, and split by commas
        student_id = line[0] # The first element is the student ID
        grades = [] # Initialize an empty list to hold the grades for this student

        for grade in line[1:]: # Iterate over the remaining elements in the line
            grades.append(float(grade)) # Convert each grade to a float and add it to the grades list, copilot helped here

        if student_id in grade_book: 
            grade_book[student_id].extend(grades) # If the student ID already exists, extend the existing list of grades, use of extend as indicated in directions
        else:
            grade_book[student_id] = grades # If the student ID does not exist, create a new entry in the dictionary

    return grade_book 


def load_grade_book_into_existing(fname, grade_book):
    """
    This function takes a file and an existing grade book dictionary.
    It updates the dictionary in place to include the contents of the file.
    Returns None (grade_book is mutated directly).
    """
    for line in open(fname): 
        line = line.strip().split(',') # Read each line, strip whitespace, and split by commas
        student_id = line[0] # The first element is the student ID
        grades = [] # Initialize an empty list to hold the grades for this student

        for grade in line[1:]: # Iterate over the remaining elements in the line
            grades.append(float(grade)) # Convert each grade to a float and add it to the grades list, copilot helped here

        if student_id in grade_book: 
            grade_book[student_id].extend(grades) # If the student ID already exists, extend the existing list of grades
        else:
            grade_book[student_id] = grades # If the student ID does not exist, create a new entry in the dictionary


#==========================================================
def main():
    '''
    Write a description of what happens when you run
    this file here.
    '''
    # put main code here, make sure each line is indented one level, and delete this comment

    

if __name__ == '__main__':
    main()
