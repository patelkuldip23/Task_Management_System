# Unit 8 Consolidate - Task 1
# Fibonacci sequence using a recursive algorithm.


def fibonacci(number):
    """Return the Fibonacci value using recursion."""
    # Base cases stop the recursive calls.
    if number == 0:
        return 0
    if number == 1:
        return 1

    # Each value is the sum of the two previous Fibonacci values.
    return fibonacci(number - 1) + fibonacci(number - 2)


def main():
    """Get a valid position and display its Fibonacci value."""
    try:
        position = int(input("Enter a Fibonacci position (0 to 30): "))

        if 0 <= position <= 30:
            print(f"Fibonacci number at position {position}: {fibonacci(position)}")
        else:
            print("Please enter a number between 0 and 30.")
    except ValueError:
        print("Please enter a valid whole number.")


if __name__ == "__main__":
    main()
