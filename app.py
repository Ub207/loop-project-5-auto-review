# app.py - Simple calculator with a planted bug
# The auto-review system should catch this off-by-one error

def factorial(n):
    """Calculate factorial - but has an off-by-one bug"""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n):  # BUG: should be range(1, n+1)
        result *= i
    return result


def fibonacci(n):
    """Return first n Fibonacci numbers"""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib


def is_prime(num):
    """Check if a number is prime"""
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True