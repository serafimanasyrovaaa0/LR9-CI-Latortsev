import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


@pytest.mark.parametrize("x,y,result", [(8, 3, 11), (-6, 4, -2), (0, 9, 9), (0.2, 0.4, 0.6)])
def test_add(calc, x, y, result):
    assert calc.add(x, y) == pytest.approx(result)


@pytest.mark.parametrize("x,y,result", [(12, 7, 5), (3, 8, -5), (-4, -2, -2)])
def test_subtract(calc, x, y, result):
    assert calc.subtract(x, y) == pytest.approx(result)


@pytest.mark.parametrize("x,y,result", [(6, 8, 48), (-3, -5, 15), (0, 18, 0)])
def test_multiply(calc, x, y, result):
    assert calc.multiply(x, y) == pytest.approx(result)


@pytest.mark.parametrize("x,y,result", [(36, 9, 4), (7, 2, 3.5), (-12, 4, -3)])
def test_divide(calc, x, y, result):
    assert calc.divide(x, y) == pytest.approx(result)


@pytest.mark.parametrize("x", [0, 10, -10])
def test_zero_division(calc, x):
    with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
        calc.divide(x, 0)


@pytest.mark.parametrize("number,result", [
    (-4, False), (0, False), (1, False), (2, True), (5, True),
    (9, False), (29, True), (49, False), (101, True), (121, False)
])
def test_prime(calc, number, result):
    assert calc.is_prime_number(number) is result


@pytest.mark.parametrize("number", [2.5, "23", False, None])
def test_prime_invalid_type(calc, number):
    with pytest.raises(TypeError, match="Требуется целое число"):
        calc.is_prime_number(number)
