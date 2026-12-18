# Unit 2 - Question 2.3: Scientific Calculator with Exception Handling
import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n1.Add  2.Subtract  3.Multiply  4.Divide")
    print("5.Power  6.Square root  7.Log  8.Sin  9.Cos  0.Exit")
    choice = input("Enter choice: ")
    if choice == "0":
        break

    try:
        a = float(input("Enter first number: "))
        b = None
        if choice in ["1", "2", "3", "4", "5"]:
            b = float(input("Enter second number: "))

        if choice == "1":
            result = a + b
        elif choice == "2":
            result = a - b
        elif choice == "3":
            result = a * b
        elif choice == "4":
            result = a / b
        elif choice == "5":
            result = a ** b
        elif choice == "6":
            if a < 0:
                raise NegativeSqrtError("Cannot find square root of a negative number.")
            result = math.sqrt(a)
        elif choice == "7":
            result = math.log(a)
        elif choice == "8":
            result = math.sin(math.radians(a))
        elif choice == "9":
            result = math.cos(math.radians(a))
        else:
            raise ValueError("Invalid choice")

    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except OverflowError:
        print("Number is too large.")
    except NegativeSqrtError as e:
        print(e)
    else:
        print("Result:", result)
        history.append((choice, a, b, result))
    finally:
        print("Audit: operation completed.")

print("\nCalculation history:")
for item in history:
    print(item)
