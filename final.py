'''
Name Julie Drogsvold
Date 03 July 2025
Class ISTA 130 Summer
'''




# def word_count(text):
#     # Convert the text to lowercase to make case insensitive comparison
#     text = text.lower()

#     #Split the text into words using the spaces
#     words = text.split()

#     #initialize an empty dictionary to hold word counts
#     counts = {}

#     #iterate through each word in the list
#     for word in words:
#         # If the word is already in the dictionary, add to its count
#         if word in counts:
#             counts[word] += 1
#         #otherwise add the word to the dictionary with a count of 1
#         else:
#             counts[word] = 1

#     #return the dictionary containing word counts
#     return counts


# def csv_sum(fname):

#     result = [] #create an empty list
#     #Open the file for reading
#     for line in open(fname):
#         line = line.strip().split(',') #strip whitespace and split the line into a list of strings, using the commas

#         #convert each string to a float
#         total = 0
#         for num in line: #iterates through each number
#             total += float(num) #makes it a float and adds each iteration together

#         #append the total to the result list
#         result.append(total)


#     return result

class Student:
    # The __init__ method initializes a new Student object with the given information
    def __init__(self, name, id_number, gpa, phone, email):
        self.name = name        # Assign the student's name to an instance variable
        self.id_number = id_number  # Assign the student's ID number
        self.gpa = gpa          # Assign the student's GPA
        self.phone = phone      # Assign the student's phone number
        self.email = email      # Assign the student's email

    # The __repr__ method defines how the object is printed
    def __repr__(self):
        return ('Name: ' + self.name +
                '\nID: ' + self.id_number +
                '\nGPA: ' + self.gpa +
                '\nPhone Number: ' + self.phone +
                '\nEmail: ' + self.email)

    # This method returns a dictionary mapping the student's name to a list of their info
    def student_dict(self):
        # Create a dictionary with the student's name as key,
        # and a list of [id_number, gpa, phone, email] as the value
        return {self.name: [self.id_number, self.gpa, self.phone, self.email]}



# def main():

# #     # result = word_count('please please please help')
# #     # print(result)
    
# #     result = csv_sum('sample.csv')

# #     print(result)


# if __name__ == '__main__':
#     main()


def main():
    # Create a sample student
    s = Student("Syd", "123456789", "3.27", "520-555-5555", "syd@email.arizona.edu")
    
    # Print the object (this uses __repr__)
    print(s)
    
    # Print the dictionary representation
    print(s.student_dict())

if __name__ == '__main__':
    main()

