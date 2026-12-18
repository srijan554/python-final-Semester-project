# Unit 2 - Question 2.2: Functions, Recursion, Lambda, Map and Filter
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(numbers):
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])

def greet(name, course="Python"):  # Default argument
    print(name, "is learning", course)

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
number = int(input("Enter a number for factorial: "))

print("Factorial:", factorial(number))
print("First 7 Fibonacci terms:", [fibonacci(i) for i in range(7)])
print("Sum of list:", recursive_sum(numbers))
greet(name="Student", course="Python Programming")  # Keyword arguments

cleaned = list(filter(lambda x: x >= 0, numbers))
evens = list(filter(lambda x: x % 2 == 0, cleaned))
squares = list(map(lambda x: x * x, evens))
discounted = list(map(lambda x: x * 0.90, evens))

print("Without negative numbers:", cleaned)
print("Even numbers:", evens)
print("Squares of even numbers:", squares)
print("After 10% discount:", discounted)
