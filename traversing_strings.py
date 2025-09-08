'''
Author: Julie Drogsvold
Date: 8 June 2025
Class: ISTA 130
Section Leader: Julie Drogsvold

Description:
ISTA 130 
'''

# put all of your import statements below this line and then delete this comment

# put all of your function definitions below this line and then delete this comment



#question 1

def for_loop(word, n):
    for i in range(len(word)): #indexes word
        print(word[i] * n) #takes each index of the letter and repeats it n times



#question 2

def while_loop(word, n):

    i = 0
    while i < len(word): #repeats until the function is false
        print(word[i] * n) #goes throught the word until there are no more charcters
    
        i += 1

'''
n = 3
word = 'Blueberry'
returns the same for the for_loop and while_loop
'''
#question 4


def underscored(camel_word):
    snake_word = ''
    for ch in camel_word:
        if ch.isupper():
            snake_word += '_' + ch.lower()
        else:
            snake_word += ch
    #print(snake_word) #... I used this to test it out
    return snake_word




#==========================================================
def main():
    '''
    Write a description of what happens when you run
    this file here.
    '''
    # put main code here, make sure each line is indented one level, and delete this comment
for_loop('Blueberry', 3)
while_loop('Blueberry', 3)
underscored('aStringThatLooksLikeThis')

if __name__ == '__main__':
    main()
