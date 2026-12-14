def fibonacci(n):
    fib = [0] * n
    a, b = 0, 1
    step_count = 0

    for i in range(n):
        fib[i] = a
        step_count += 1
        a, b = b, a + b

    return fib, step_count


def recursive_fibb(n):
    fib = [0] * n

    def generate(index, a, b):
        if index == n:
            return 0

        fib[index] = a
        remaining_steps = generate(index + 1, b, a + b)

        return remaining_steps + 1

    step_count = generate(0, 0, 1)

    return fib, step_count


n = int(input("Enter total numbers to print in Fibonacci series: "))

if n < 0:
    print("Please enter a non-negative number.")

else:
    iterative_series, iterative_steps = fibonacci(n)
    recursive_series, recursive_steps = recursive_fibb(n)

    print("\nFibonacci Series (Non-Recursive):", iterative_series)
    print("Step Count (Non-Recursive):", iterative_steps)

    print("\nFibonacci Series (Recursive):", recursive_series)
    print("Step Count (Recursive):", recursive_steps)



# def fibonacci(n):
#     fib = [0] * n
#     a, b = 0, 1

#     for i in range(n):
#         fib[i] = a
#         a, b = b, a + b

#     return fib


# def recursive_fibb(n):
#     fib = [0] * n

#     def generate(index, a, b):
#         if index == n:
#             return
#         fib[index] = a
#         generate(index + 1, b, a + b)

#     generate(0, 0, 1)
#     return fib


# n = int(input("Enter total numbers to print in Fibonacci series: "))

# if n < 0:
#     print("Please enter a non-negative number.")
# else:
#     print("\nFibonacci Series (Non-Recursive):", fibonacci(n))
#     print("Fibonacci Series (Recursive):", recursive_fibb(n))