#palindrome
def is_palindrome(s: str):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True

result = is_palindrome(input("Enter a string: "))
print(result)

#factorial
num = int(input("Enter a number: "))
factorial = 1

if num < 0:
    print("Factorial does not exist for negative numbers.")
else:
    for i in range(1, num + 1):
        factorial *= i
    print("Factorial is:", factorial)