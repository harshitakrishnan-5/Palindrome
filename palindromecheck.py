import sys

if len(sys.argv) < 2:
    print("Error")
else:
    s = sys.argv[1]
    if len(s) < 4:
        print("Error")
    elif s == s[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")

