# Solution: Even or Odd
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
    return "Odd"
    
# Here we have a function called even_or_odd that takes a number as input. It checks if the number is divisible by 2 (i.e., even) and returns "Even" if true, otherwise it returns "Odd".
# Solution: Convert a Number to a String
def number_to_string(num):
    return str(num)
    
# This function takes a number as input and converts it to a string using the built-in str() function, then returns the resulting string.   

# Solution: Remove string spaces
def no_space(x):
    return x.replace(" ", "")

#Or, if you chose Vowel Count
def getCount(inputStr):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in inputStr:
        if char in vowels:
            count += 1
    return count