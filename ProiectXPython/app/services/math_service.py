def calculate_pow(base: int, exp: int) -> int:
    return base ** exp

def calculate_fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def calculate_factorial(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
