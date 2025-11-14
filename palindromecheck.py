s = input("Enter a string: ")

if len(s) < 4:
    print("Error: Enter at least 4 characters")
else:
    if s == s[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")
