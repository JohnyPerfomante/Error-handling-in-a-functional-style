# Аналіз коду
# при b = 0: divide(10, 0) буде виняток ZeroDivisionError: division by zero. Це runtime exception, який перериває виконання програми, піднімається вгору по стеку викликів

# try/except
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

# Недоліки try/except: Прихована логіка result = divide(a, b). Контракт функції неявний
# Побічні ефекти except ZeroDivisionError: print("Error"). Функція взаємодіє з зовнішнім середовищем, стає нечистою та її результат більше не залежить тільки від аргументів.
# Наслідки: складніше тестувати, складніше передбачити поведінку, неможливо безпечно використовувати в композиції.

# Складність композиції:
def process(x):
    return divide(10, x) + 5
# Якщо divide поверне None: None + 5 - TypeError. І це вже є проблемою, оскільки потрібно всюди перевіряти None, ламаються ланцюжки викликів, код засмічується перевірками:
#res = divide(10, x)
#if res is None:
#    return None
#return res + 5

# Це знижує декларативність, ускладнює pipeline-підхід, порушує принцип композиції функцій.