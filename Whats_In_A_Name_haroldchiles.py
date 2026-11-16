'''
Name: Harold Chiles

Description: This is a program where the main function slices and dices
your name, and can contort it in many ways. The goal is to manipulate strings.

Bugs: During running I did not encounter any bugs I could not solve, but one
item I want to bring up is that while valueError ends the code effectively it
does not give the user another chance to continue.

Bonus: I wrote a menu for easy use

Author: Harold Chiles

Log: 1.0- 9/30/2026 I created the code
     1.1- 11/9/2026 I edited the documentation
'''
import random

def reverse_word(user_word):

    """Description: Reverses and prints the input string.

    Args:
        user_word (string): The string to be reversed.
    """
    reverse_it = user_word[::-1]
    return reverse_it

def first_name (user_word):

    """Discription: Extracts and prints the first name from a space-separated full name string.

    Args:
        user_word (str): A space-separated string containing names.
    """

    names = user_word.split(" ")                #You split the name every time there is a space
    first_name = names[0]                       #The first name is the indicy 0 and 
    return first_name

def middle_name (user_word):

    """Discription: Extracts and prints middle name(s) if more than two names are provided.

    Args:
        user_word (str): A space-separated string containing names.
    """

    names = user_word.split(" ")        
    ln = len(names)
    if ln > 2:
        names.pop(0)                        #You remove the first name from the persons name
        names.pop()                         #you remove the last name from the persons name
        return names                        #you return the name without the first and last names
    
def last_name (user_word):

    """Discription: Extracts and prints the last name from a space-separated full name string.

    Args:
        user_word (str): A space-separated string containing names.
    """

    names = user_word.split(" ")
    ln = len(names)
    last_name = names[ln-1]                 #the code is used to retrieve the last name
    return last_name

def hyphen_check(user_word):

    """Discription: Checks whether the input string contains a hyphen and prints the result.

    Args:
        user_word (str): The string to inspect for hyphens.
    """

    if '-' in user_word:
        return True
    else:
        return False

def total_vowel_count(user_word, vowels, vowel_count):

    """Discription: Calculates the total number of vowels present in the input string.

    Args:
        user_word (str): The input string to evaluate.
        vowels (list of str): A list of characters recognized as vowels.
        vowel_count (int): The starting counter value.

    Returns:
        int: The updated total count of vowels found.
    """

    for char in user_word:          #for characters in the word
        if char in vowels:         #for each letter in the vowel set add 1 to vowel count
            vowel_count += 1
        else:
            continue
    return vowel_count              #returns the amount of vowels in your full name

def specific_vowels(user_word, vowel_user_wants, specific_vowel):

    """Discription: Prompts the user for a specific vowel and counts its occurrences in their name.

    Args:
        user_word (string): The string to search through.
        vowel_user_wants (string): Variable to store user input vowel choice.
        specific_vowel (int): The initial count variable.

    Returns:
        - specific_vowel (int): Total occurrences of the selected vowel.
        - vowel_user_wants (str): The chosen vowel character.
    """

    specific_vowel = 0
    vowel_user_wants = input('what vowel do you want to look for: ')
    for char in user_word:
        if char in vowel_user_wants:
            specific_vowel += 1
        else: 
            continue
    return specific_vowel,vowel_user_wants                      #return the amount of vowels the user wanted and the vowel the user wanted

def consonant_frequency(user_word):

    """Discription: Counts and prints the total number of consonants in the input string.

    Args:
        user_word (str): The string to break down for consonants.
    """

    letters = list(user_word)
    consonant_count = 0
    consonants = [
    'b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z',
    'B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'X', 'Y', 'Z'
]
    for letter in letters:
        if letter in consonants:
            consonant_count += 1
    return consonant_count                      #returns the amount of consonants in the name to the user

def palindrome_check(user_word):

    """Discription: Checks if the first name is a palindrome.

    Args:
        user_word (str): A space-separated list of the names, but only for first one.
    """

    split_names = user_word.split(" ")
    first_name_palindrome = split_names.pop(0)
    palindrome = first_name_palindrome[::-1]                #this reverses the order of the name
    if palindrome == first_name_palindrome:                 #this checks the name and if it is the same as the reversed one
        return True
    else:
        return False
 
def scrambled_word(user_word):

    """DiscriptionRandomly shuffles the characters in the input string.

    Args:
        user_word (str): The string to scramble.

    Returns:
        str: A new string with characters in randomized order.
    """
    
    scramble = "".join(random.sample(user_word, len(user_word)))            #this takes a random character from the name and joins them in scramble together
    return(scramble)

def lower_case(user_word):

    """
    Description: Converts all uppercase characters in a string to lowercase and
    leaves non-uppercase characters unchanged.

    Parameters:
    - user_word: the string to convert to lowercase

    Returns:
    - str: the resulting lowercase string
    """

    lower_name = []
    for i in user_word:
        if 65<= ord(i) <= 90:                           #ord refers back to a characterized list of python letter translations
            newletter1 = ord(i) + 32
            newletter = chr(newletter1)
            lower_name.append(newletter)
        else:
            lower_name.append(i)

    lower_name_final = "".join(lower_name)              #combines the letters together into a new lowercase name

    return lower_name_final

def upper_case(user_word):

    """
    Description: Converts all lowercase characters in a string to uppercase 
    and leaves non-lowercase characters unchanged.

    Parameters:
    - user_word: the string to convert to uppercase

    Returns:
    - str: the end uppercase string
    """

    upper_name = []
    for i in user_word:
        if 97<= ord(i) <= 122:                    #ord refers back to a characterized list of python letter translations
            newletter1 = ord(i) + 32
            newletter1 = ord(i) - 32
            newletter = chr(newletter1)
            upper_name.append(newletter)
        else:
            upper_name.append(i)
    
    upper_name_final = "".join(upper_name)         #this takes the letters and combines the uppercase words together
    
    return upper_name_final

def initials(user_word):

    """
    Description: Extracts the first character from each word in a string 
    and combines them into a single string.

    Parameters:
    - user_word: a string representing a full name

    Returns:
    - str: a string composed of the first letter of each word
    """

    Initial_list = []
    names = user_word.split(" ")
    ln = len(names)                             #for the amount of seperate sets when split at the space
    for name in names:
        Initial_list.append(name[0])            #takes the first letter from each of the names into a set
        
    initial_final = "".join(Initial_list)       #joins the initials together

    return initial_final
        
def main():

    """
    Description: A menu is presented that compiles many different functions
    a user could want to use. There are a total of 14 options

    Parameters:
    - user_word: the string input to be processed by menu selections
    - vowels: a list of vowels 
    - vowel_count: a place to keep track of vowel count
    - specific_vowel: keeps track of how many times the vowel the user wants comes up
    - vowel_user_wants: the specific vowel selected

    Returns:
    - None: exits the loop when menu choice 14 is selected (or returns ValueError on invalid menu options)
    """



    user_word = input("give me your name: ")
    vowels = ['a','e','i','o','u','y']
    vowel_count = 0
    specific_vowel = 0

    vowel_user_wants = []                                                           #saves the vowel the user wants to look at

    while True:                                                                     #while the code is running
        user_choice1 = input('''which function would you like to call? 
        1. First Name. 
        2. Middle name. 
        3. Last name. 
        4. reverse your name. 
        5. see if your name has a hyphen.  
        6. see how many vowels are in your name. 
        7. find the count of a specific vowel. 
        8. see how many consonants you have in your name. 
        9. see if your first name is a palindrome. 
        10. Scramble your name into a random set of letters.
        11. Make your name lowercase
        12. Make your name uppercase
        13. Initials
        14. Exit
          ''')
        user_choice = int(user_choice1)                                                 #the user choice has to be an integer
    
        if user_choice == 1: 
            print(first_name(user_word))
        elif user_choice == 2:
            print(middle_name(user_word))
        elif user_choice == 3:
            print(last_name(user_word))
        elif user_choice == 4:    
            print(reverse_word(user_word))
        elif user_choice == 5:   
            hyphen_check(user_word)
            if hyphen_check(user_word) == True:
                print("your name has a hyphen, congrats. ")
            elif hyphen_check(user_word) == False: 
                print("Your name does not have a hyphen and is not special. ")
        elif user_choice == 6:    
            print(total_vowel_count(user_word, vowels, vowel_count))
        elif user_choice == 7:   
            print(specific_vowels(user_word, vowel_user_wants, specific_vowel))
        elif user_choice == 8:   
            print(consonant_frequency(user_word))
        elif user_choice == 9:    
            palindrome_check(user_word)
            if palindrome_check(user_word) == True:
                print("Your name is a palindrome. You are special.")
            elif palindrome_check(user_word) == False:
                print("your name is not a palindrome. ")
        elif user_choice == 10:   
            print(scrambled_word(user_word))
        elif user_choice == 11:
            print(lower_case(user_word))
        elif user_choice == 12:
            print(upper_case(user_word))
        elif user_choice == 13:
            print(initials(user_word))
        elif user_choice == 14:
            break
        else:                                                                                       #make sure that errors are contained
            print("enter something reasonable. ")

main()                                                              #run the main
