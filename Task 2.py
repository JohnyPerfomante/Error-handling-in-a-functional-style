# Safe-функція
def safe_divide(a, b):
    if b == 0:
        return ("error", "division by zero")
    else:
        return ("ok", a / b)
# Приклад
safe_divide(10, 2)
('ok', 5.0)

safe_divide(10, 0)
('error', 'division by zero')