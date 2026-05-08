# -*- coding: utf-8 -*-
"""
Декоратори / Middleware
20 практичних завдань на Python.

Файл можна запускати напряму:
python decorators_middleware_tasks.py
"""

from functools import wraps
import time


def print_title(number, title):
    print("\n" + "=" * 80)
    print(f"Завдання {number}. {title}")
    print("=" * 80)


# =============================================================================
# Завдання 1. Функція, що повертає функцію
# =============================================================================

def outer():
    def inner():
        print("Hello from inner")

    return inner


def task_1_demo():
    print_title(1, "Функція, що повертає функцію")

    func = outer()
    func()

    print("\nПояснення:")
    print("- У Python функція є об'єктом першого класу: її можна зберігати у змінній,")
    print("  передавати як аргумент і повертати з іншої функції.")
    print("- outer є прикладом функції вищого порядку, бо вона повертає іншу функцію.")


# =============================================================================
# Завдання 2. Ручне обгортання функції
# =============================================================================

def greet_task_2(name):
    return f"Hello, {name}"


def wrapper(func):
    def inner(name):
        print("Before function call")
        result = func(name)
        print("After function call")
        return result

    return inner


def task_2_demo():
    print_title(2, "Ручне обгортання функції")

    wrapped_greet = wrapper(greet_task_2)
    result = wrapped_greet("Anna")
    print("Result:", result)

    print("\nПояснення:")
    print("- wrapper приймає функцію func і повертає нову функцію inner.")
    print("- inner додає дії до і після виклику оригінальної функції.")
    print("- Поведінка greet змінюється: тепер навколо її виклику з'являються додаткові print.")


# =============================================================================
# Завдання 3. Декоратор логування
# =============================================================================

def logger(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result

    return inner


@logger
def square(x):
    return x * x


@logger
def add(a, b):
    return a + b


@logger
def make_message(name, prefix="Hello"):
    return f"{prefix}, {name}"


def task_3_demo():
    print_title(3, "Декоратор логування")

    square(5)
    add(10, 20)
    make_message("Oleh", prefix="Hi")


# =============================================================================
# Завдання 4. Декоратор вимірювання часу
# =============================================================================

def timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()

        print(f"Execution time for {func.__name__}: {end_time - start_time:.6f} seconds")
        return result

    return inner


@timer
def slow_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total


def task_4_demo():
    print_title(4, "Декоратор вимірювання часу")

    print("slow_sum(10_000):", slow_sum(10_000))
    print("slow_sum(100_000):", slow_sum(100_000))
    print("slow_sum(1_000_000):", slow_sum(1_000_000))


# =============================================================================
# Завдання 5. Декоратор перевірки аргументу
# =============================================================================

def positive_only(func):
    @wraps(func)
    def inner(*args, **kwargs):
        all_values = list(args) + list(kwargs.values())

        for value in all_values:
            if isinstance(value, (int, float)) and value <= 0:
                return "Error: all numeric arguments must be positive"

        return func(*args, **kwargs)

    return inner


@positive_only
def multiply(a, b):
    return a * b


def task_5_demo():
    print_title(5, "Декоратор перевірки аргументу")

    print("multiply(2, 3):", multiply(2, 3))
    print("multiply(-2, 3):", multiply(-2, 3))
    print("multiply(2, b=5):", multiply(2, b=5))

    print("\nПояснення:")
    print("- positive_only перевіряє всі позиційні та іменовані аргументи.")
    print("- Якщо числовий аргумент не є додатним, оригінальна функція не викликається.")
    print("- Отже, декоратор додає до функції правило валідації перед виконанням.")


# =============================================================================
# Завдання 6. Декоратор для *args і **kwargs
# =============================================================================

def debug_args(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Function: {func.__name__}")
        print("Positional args:", args)
        print("Keyword args:", kwargs)
        return func(*args, **kwargs)

    return inner


@debug_args
def no_arguments():
    return "No arguments function"


@debug_args
def sum_numbers(a, b, c):
    return a + b + c


@debug_args
def greet_task_6(name, prefix="Hello"):
    return f"{prefix}, {name}"


def task_6_demo():
    print_title(6, "Декоратор для *args і **kwargs")

    print(no_arguments())
    print(sum_numbers(1, 2, 3))
    print(greet_task_6("Ivan", prefix="Good morning"))


# =============================================================================
# Завдання 7. Декоратор збереження метаданих
# =============================================================================

def simple_decorator_without_wraps(func):
    def inner(*args, **kwargs):
        return func(*args, **kwargs)

    return inner


def simple_decorator_with_wraps(func):
    @wraps(func)
    def inner(*args, **kwargs):
        return func(*args, **kwargs)

    return inner


@simple_decorator_without_wraps
def original_function_without_wraps():
    return "Without wraps"


@simple_decorator_with_wraps
def original_function_with_wraps():
    return "With wraps"


def task_7_demo():
    print_title(7, "Декоратор збереження метаданих")

    print("Name without wraps:", original_function_without_wraps.__name__)
    print("Name with wraps:", original_function_with_wraps.__name__)

    print("\nПояснення:")
    print("- Без functools.wraps після декорування ім'я функції стає inner.")
    print("- wraps копіює метадані оригінальної функції: __name__, __doc__ тощо.")
    print("- Це потрібно для логування, документації, тестування та дебагу.")


# =============================================================================
# Завдання 8. Параметризований декоратор
# =============================================================================

def repeat(n):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            result = None

            for _ in range(n):
                result = func(*args, **kwargs)

            return result

        return inner

    return decorator


@repeat(3)
def say_hi():
    print("Hi")


def task_8_demo():
    print_title(8, "Параметризований декоратор")

    say_hi()

    print("\nПояснення:")
    print("- repeat(n) спочатку приймає параметр n.")
    print("- Потім повертає справжній декоратор decorator.")
    print("- decorator приймає функцію, а inner виконує її n разів.")
    print("- Додаткова вкладеність потрібна, бо декоратор має власний параметр.")


# =============================================================================
# Завдання 9. Параметризований логер
# =============================================================================

def log_with_prefix(prefix):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            print(f"[{prefix}] Calling function: {func.__name__}")
            result = func(*args, **kwargs)
            print(f"[{prefix}] Result: {result}")
            return result

        return inner

    return decorator


@log_with_prefix("INFO")
def run_info_task():
    return "Info task done"


@log_with_prefix("WARNING")
def run_warning_task():
    return "Warning task done"


@log_with_prefix("ERROR")
def run_error_task():
    return "Error task done"


def task_9_demo():
    print_title(9, "Параметризований логер")

    run_info_task()
    run_warning_task()
    run_error_task()


# =============================================================================
# Завдання 10. Проста middleware-обгортка
# =============================================================================

def middleware(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print("Before request")
        result = func(*args, **kwargs)
        print("After request")
        return result

    return inner


def handle_request_task_10():
    return "OK"


def task_10_demo():
    print_title(10, "Проста middleware-обгортка")

    wrapped_handle_request = middleware(handle_request_task_10)
    print("Response:", wrapped_handle_request())

    print("\nПояснення:")
    print("- Middleware виконує додаткову логіку навколо обробки запиту.")
    print("- Тут до handle_request додаються дії Before request і After request.")


# =============================================================================
# Завдання 11. Middleware для авторизації
# =============================================================================

def require_auth(func):
    @wraps(func)
    def inner(user, *args, **kwargs):
        if not user.get("authenticated"):
            return "Access denied"

        return func(user, *args, **kwargs)

    return inner


@require_auth
def dashboard(user):
    return f"Welcome, {user['name']}"


def task_11_demo():
    print_title(11, "Middleware для авторизації")

    authorized_user = {"name": "Anna", "authenticated": True}
    unauthorized_user = {"name": "Petro", "authenticated": False}

    print("Authorized:", dashboard(authorized_user))
    print("Unauthorized:", dashboard(unauthorized_user))


# =============================================================================
# Завдання 12. Middleware для обробки помилок
# =============================================================================

def handle_errors(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as error:
            return f"Friendly error message: {error}"

    return inner


@handle_errors
def divide(a, b):
    return a / b


def task_12_demo():
    print_title(12, "Middleware для обробки помилок")

    print("divide(10, 2):", divide(10, 2))
    print("divide(10, 0):", divide(10, 0))


# =============================================================================
# Завдання 13. Комбінування декораторів
# =============================================================================

@logger
@timer
@positive_only
def process_data(x):
    return x * 2


def task_13_demo():
    print_title(13, "Комбінування декораторів")

    print("process_data(5):")
    print(process_data(5))

    print("\nprocess_data(-5):")
    print(process_data(-5))

    print("\nПояснення:")
    print("- Декоратори застосовуються знизу вгору:")
    print("  process_data = logger(timer(positive_only(process_data)))")
    print("- Під час виклику виконання йде зовні всередину:")
    print("  спочатку logger, потім timer, потім positive_only, потім сама функція.")
    print("- Якщо positive_only повертає помилку, основна функція не виконується.")


# =============================================================================
# Завдання 14. Побудова middleware-ланцюжка вручну
# =============================================================================

def log_request(func):
    @wraps(func)
    def inner(user, *args, **kwargs):
        print(f"Request from user: {user.get('name', 'Unknown')}")
        return func(user, *args, **kwargs)

    return inner


def authorize(func):
    @wraps(func)
    def inner(user, *args, **kwargs):
        if not user.get("authenticated"):
            return "Access denied"

        return func(user, *args, **kwargs)

    return inner


def handle_request_task_14(user):
    return f"Request handled for {user['name']}"


def task_14_demo():
    print_title(14, "Побудова middleware-ланцюжка вручну")

    user = {"name": "Olena", "authenticated": True}
    unauthorized_user = {"name": "Max", "authenticated": False}

    chain = handle_errors(authorize(log_request(handle_request_task_14)))

    print("Authorized:", chain(user))
    print("Unauthorized:", chain(unauthorized_user))

    print("\nПояснення:")
    print("- Ланцюжок middleware будується вкладенням функцій.")
    print("- Кожна middleware приймає функцію і повертає її обгорнуту версію.")


# =============================================================================
# Завдання 15. Rate limiting
# =============================================================================

def limit_calls(n):
    def decorator(func):
        call_count = 0

        @wraps(func)
        def inner(*args, **kwargs):
            nonlocal call_count

            if call_count >= n:
                return "Call limit exceeded"

            call_count += 1
            return func(*args, **kwargs)

        return inner

    return decorator


@limit_calls(3)
def ping():
    return "pong"


def task_15_demo():
    print_title(15, "Rate limiting")

    print("Call 1:", ping())
    print("Call 2:", ping())
    print("Call 3:", ping())
    print("Call 4:", ping())
    print("Call 5:", ping())

    print("\nПояснення:")
    print("- Лічильник call_count зберігається у замиканні декоратора.")
    print("- nonlocal дозволяє змінювати call_count всередині inner.")
    print("- Після n викликів функція перестає виконуватись.")


# =============================================================================
# Завдання 16. Кешування результатів
# =============================================================================

def simple_cache(func):
    cache = {}

    @wraps(func)
    def inner(*args, **kwargs):
        # Для простоти ключ формуємо з позиційних аргументів і відсортованих kwargs.
        key = (args, tuple(sorted(kwargs.items())))

        if key in cache:
            print("From cache")
            return cache[key]

        result = func(*args, **kwargs)
        cache[key] = result
        return result

    return inner


@simple_cache
def square_cached(x):
    print("Calculating...")
    return x * x


def task_16_demo():
    print_title(16, "Кешування результатів")

    print("First call square_cached(5):", square_cached(5))
    print("Second call square_cached(5):", square_cached(5))
    print("Call square_cached(7):", square_cached(7))


# =============================================================================
# Завдання 17. Middleware для валідації даних
# =============================================================================

def validate_name(func):
    @wraps(func)
    def inner(data, *args, **kwargs):
        if "name" not in data:
            return "Error: name is required"

        if not data["name"]:
            return "Error: name cannot be empty"

        return func(data, *args, **kwargs)

    return inner


@validate_name
def create_user(data):
    return f"User {data['name']} created"


def task_17_demo():
    print_title(17, "Middleware для валідації даних")

    print(create_user({"name": "Anna"}))
    print(create_user({"name": ""}))
    print(create_user({"age": 25}))


# =============================================================================
# Завдання 18. Декоратор як чиста трансформація поведінки
# =============================================================================

def to_uppercase_result(func):
    @wraps(func)
    def inner(*args, **kwargs):
        result = func(*args, **kwargs)

        if isinstance(result, str):
            return result.upper()

        return result

    return inner


@to_uppercase_result
def greet_task_18(name):
    return f"Hello, {name}"


@to_uppercase_result
def get_number():
    return 123


def task_18_demo():
    print_title(18, "Декоратор як чиста трансформація поведінки")

    print(greet_task_18("Nazar"))
    print(get_number())

    print("\nПояснення:")
    print("- Декоратор можна розглядати як трансформацію функції:")
    print("  він приймає одну функцію і повертає іншу функцію з новою поведінкою.")
    print("- to_uppercase_result не змінює код greet, але змінює результат її виконання.")


# =============================================================================
# Завдання 19. Compose для декораторів
# =============================================================================

def compose_decorators(d1, d2):
    def composed(func):
        return d1(d2(func))

    return composed


def add_before_message(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print("Before from first decorator")
        return func(*args, **kwargs)

    return inner


def add_after_message(func):
    @wraps(func)
    def inner(*args, **kwargs):
        result = func(*args, **kwargs)
        print("After from second decorator")
        return result

    return inner


@compose_decorators(add_before_message, add_after_message)
def task_19_function():
    print("Original function")
    return "Done"


def task_19_demo():
    print_title(19, "Compose для декораторів")

    result = task_19_function()
    print("Result:", result)

    print("\nПояснення:")
    print("- compose_decorators(d1, d2) створює новий декоратор.")
    print("- Він застосовує два декоратори як d1(d2(func)).")


# =============================================================================
# Завдання 20. Functional Request Processing Engine
# =============================================================================

def engine_logger(func):
    @wraps(func)
    def inner(user, value, *args, **kwargs):
        print(f"[LOGGER] Function: {func.__name__}")
        print(f"[LOGGER] User: {user.get('name', 'Unknown')}, value: {value}")
        result = func(user, value, *args, **kwargs)
        print(f"[LOGGER] Result: {result}")
        return result

    return inner


def engine_require_auth(func):
    @wraps(func)
    def inner(user, value, *args, **kwargs):
        if not user.get("authenticated"):
            return "Access denied"

        return func(user, value, *args, **kwargs)

    return inner


def engine_validate_positive(func):
    @wraps(func)
    def inner(user, value, *args, **kwargs):
        if isinstance(value, (int, float)) and value <= 0:
            return "Error: value must be positive"

        return func(user, value, *args, **kwargs)

    return inner


def engine_handle_errors(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as error:
            return f"Friendly error message: {error}"

    return inner


def engine_timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"[TIMER] {func.__name__}: {end_time - start_time:.6f} seconds")
        return result

    return inner


def handle_request(user, value):
    if value == 999:
        raise ValueError("Artificial internal error")

    return f"Processed value: {value}"


# Ланцюжок:
# 1. engine_handle_errors — зовнішній шар, щоб перехопити будь-яку помилку.
# 2. engine_logger — логування запиту і результату.
# 3. engine_timer — вимірювання часу.
# 4. engine_require_auth — перевірка авторизації.
# 5. engine_validate_positive — перевірка даних.
# 6. handle_request — базова бізнес-логіка.
request_engine = engine_handle_errors(
    engine_logger(
        engine_timer(
            engine_require_auth(
                engine_validate_positive(handle_request)
            )
        )
    )
)


def task_20_demo():
    print_title(20, "Functional Request Processing Engine")

    authorized_user = {"name": "Anna", "authenticated": True}
    unauthorized_user = {"name": "Petro", "authenticated": False}

    print("\nСценарій 1: авторизований користувач і коректні дані")
    print(request_engine(authorized_user, 10))

    print("\nСценарій 2: неавторизований користувач")
    print(request_engine(unauthorized_user, 10))

    print("\nСценарій 3: від'ємне значення")
    print(request_engine(authorized_user, -5))

    print("\nСценарій 4: помилка всередині функції")
    print(request_engine(authorized_user, 999))

    print("\nПояснення:")
    print("- Система складається з middleware, кожна з яких додає окремий шар поведінки.")
    print("- Це функціональний підхід: кожен шар приймає функцію і повертає нову функцію.")
    print("- У результаті формується єдиний request processing pipeline.")


# =============================================================================
# Запуск усіх завдань
# =============================================================================

def main():
    task_1_demo()
    task_2_demo()
    task_3_demo()
    task_4_demo()
    task_5_demo()
    task_6_demo()
    task_7_demo()
    task_8_demo()
    task_9_demo()
    task_10_demo()
    task_11_demo()
    task_12_demo()
    task_13_demo()
    task_14_demo()
    task_15_demo()
    task_16_demo()
    task_17_demo()
    task_18_demo()
    task_19_demo()
    task_20_demo()


if __name__ == "__main__":
    main()
