from math import isqrt


class Calculator:
    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

    def multiply(self, x, y):
        return x * y

    def divide(self, x, y):
        if y == 0:
            raise ZeroDivisionError("Деление на ноль")
        return x / y

    def is_prime_number(self, number):
        if isinstance(number, bool) or not isinstance(number, int):
            raise TypeError("Требуется целое число")
        if number < 2:
            return False
        return all(number % divisor != 0
                   for divisor in range(2, isqrt(number) + 1))
