'''
Author: Julie Drogsvold
Date: 3 July 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
List practice code tutorial

Question Prompt:
Write code that does the following. Create a list that has the values "Arizona",
"California", and "New Mexico" in it. Add the value "Utah" to the end of the
list. Add the value "Oregon" at the beginning of the list. Use a for loop to change all of
the values in the list to uppercase. Use a while loop to change them all to lowercase.
Eliminate the first element in the list. Eliminate the last. (Hint: append, insert, pop)
'''
#put all of your function def below


my_list = ['Arizona', 'California', 'New Mexico']

print(my_list)

#add Utah



my_list.append('Utah')
print(my_list)


#add Oregon to the beginning of the list
my_list.insert(0, 'Oregon')
print()
print(my_list)

#change values to upper case using a for loop
for i in range(len(my_list)):
    my_list[i] = my_list[i].upper()
print("Uppercase: ", my_list)

#now use a while loop to change values to all lower case
i = 0

while i < len(my_list):
    my_list[i] = my_list[i].lower()
    i += 1
print("Lowercase: ", my_list)

# Now we want to eliminate the first element in the list
popped_0 = my_list.pop(0)

print()
print(my_list)
print("popped_0: ", popped_0) #popped_0 is still indexed, oregon

# Now we want to eliminate the last element in the list


popped_last = my_list.pop()
print()
print(my_list)
print("popped_last: ", popped_last) #popped_last is still indexed, utah

