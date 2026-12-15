# Non-recursive (Iterative)
def fib_iterative(n):
    series = []
    a, b = 0, 1
    steps = 0

    for i in range(n):
        series.append(a)
        a, b = b, a + b
        steps += 1

    return series, steps


# Recursive
def fib_recursive(n):
    if n <= 1:
        return n, 1

    val1, steps1 = fib_recursive(n - 1)
    val2, steps2 = fib_recursive(n - 2)
    return val1 + val2, 1 + steps1 + steps2


n = int(input("Enter number of terms: "))

if n < 0:
    print("Please enter a non-negative number.")
else:
    iter_series, iter_steps = fib_iterative(n)

    rec_series = []
    rec_steps = 0
    for i in range(n):
        val, steps = fib_recursive(i)
        rec_series.append(val)
        rec_steps += steps

    print("Non-Recursive:", iter_series, "| Steps:", iter_steps)
    print("Recursive    :", rec_series, "| Steps:", rec_steps)

    print("\nTime & Space Complexity:")
    print("Non-Recursive -> Time: O(n), Space: O(1) auxiliary (O(n) for storing series)")
    print("Recursive     -> Time: O(2^n), Space: O(n) call stack")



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