def factorial(x):
    if x < 0:
        print("Factorial is not defined for negative numbers.")
    if x == 0 or x == 1:
        return 1
    return x * factorial(x - 1)


def exp_x(x, n):
    abs_term = lambda t: t if t >= 0 else -t

    total = 0
    i = 0

    while i < n:
        term = (x ** (2 * i)) / factorial(2 * i)

        if i % 2 == 0:
            total += abs_term(term)
        else:
            total -= abs_term(term)
        i += 1

    return total

global_sum = 0


def geometric_recursive(n, r):
    """
    The function uses recursion to find the sum of the geometric series.
    Base case: If n is zero, add 1 to the global sum.
    Recursive step: Add r raised to the power of n to the global sum and then recurse with n-1.
    There is no need to take into account the signs of the terms in the formula
    since it represents an all-positive sum (except when r is negative).
    """
    global global_sum

    if n == 0:
        global_sum += 1
        return

    global_sum += r ** n
    geometric_recursive(n - 1, r)


x = float(input("Enter x: "))
n_exp = int(input("Enter n: "))
print("Result:", exp_x(x, n_exp))

n_geo = int(input("Enter n: "))
r_geo = float(input("Enter r: "))
global_sum = 0
geometric_recursive(n_geo, r_geo)
print("Result:", global_sum)