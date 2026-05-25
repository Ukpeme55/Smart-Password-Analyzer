import re

def detect_patterns(password):

    #list to store any patterns we find
    patterns_found = []

    #check for sequential numbers
    
    sequential_numbers = ["012", "123", "234", "345", "456", "567", "678", "789", "890", "987", "876", "765", "654", "543", "432", "321", "210"]

    for sequence in sequential_numbers:
        if sequence in password:
            patterns_found.append("Sequential numbers detected")
            break  
    #check keyboard patterns
    #these are patterns formed by adjacent keyboard keys
    keyboard_patterns = ["qwerty", "asdf", "zxcv", "qazwsx", "qweasd", "asdfgh", "zxcvbn", "yuiop", "hjkl", "1234", "4321"]

    for pattern in keyboard_patterns:
        if pattern in password.lower():
            patterns_found.append("Keyboard pattern detected")
            break  

    #check for repeated characters
    #checks if any character repeats 3 or more times in a row
    #re.search looks through the password for this pattern
    if re.search(r'(.)\1{2,}', password):
        patterns_found.append("Repeated characters detected")

    #check for word+number structure
    #checks if password is just letters followed by numbers
    if re.search(r'^[a-zA-Z]+\d+$', password):
        patterns_found.append("Word + numbers structure detected")

    #checks for word+year structure
    # Checks if password ends with a year between 1900 and 2099
    if re.search(r'(19|20)\d{2}$', password):
        patterns_found.append("Year pattern detected")

    #returns the full list of patterns found
    return patterns_found
