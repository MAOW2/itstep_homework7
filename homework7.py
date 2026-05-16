def calculator_decorator(func):
    def wrapper(expression):
        try:
            result = func(expression)
            return result
        except ZeroDivisionError:
            return "Помилка: ділення на нуль"
        except SyntaxError:
            return "Помилка: неправильний запис виразу"
        except NameError:
            return "Помилка: у виразі є невідомі символи або слова"
        except TypeError:
            return "Помилка: неправильний тип даних"
        except Exception as error:
            return "Помилка: " + str(error)
    return wrapper
@calculator_decorator
def calculate(expression):
    return eval(expression)
print(calculate("2 + 2"))
print(calculate("10 - 3"))
print(calculate("5 * 4"))
print(calculate("20 / 5"))
print(calculate("10 / 0"))
print(calculate("2 + "))
print(calculate("hello + 5"))