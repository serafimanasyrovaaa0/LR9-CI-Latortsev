from calculator import Calculator

calc = Calculator()
print("Сложение:", calc.add(8, 3))
print("Вычитание:", calc.subtract(12, 7))
print("Умножение:", calc.multiply(6, 8))
print("Деление:", calc.divide(36, 9))
print("29 — простое число:", calc.is_prime_number(29))
try:
    calc.divide(10, 0)
except ZeroDivisionError as error:
    print("Обработка исключения:", error)
