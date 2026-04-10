# CodeWars Solutions 

# Solution: Even or Odd

def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
    
# Solution: Convert a Number to a String!

def number_to_string(number):
    return str(number) 

# Solution: Remove String Spaces

def no_space(x):
    return x.replace(" ", "")

# Solution: Vowel Count

def get_count(input_str):
    count = 0
    vowels = "aeiou"
    for char in input_str:
        if char in vowels:
            count += 1
    return count