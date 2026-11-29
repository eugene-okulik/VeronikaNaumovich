def manage_operation(func):
    def wrapper(first, second):
        if first < 0 or second < 0:
            operation = '*'
        elif first == second:
            operation = '+'
        elif first > second:
            operation = '-'
        elif second > first:
            operation = '/'

        return func(first, second, operation)

    return wrapper


@manage_operation
def calc(first, second, operation):
    if operation == '+':
        return first + second
    elif operation == '-':
        return first - second
    elif operation == '*':
        return first * second
    elif operation == '/':
        return first / second


print('Введите два числа для вычисления')
num1 = float(input('Enter first number: '))
num2 = float(input('Enter second number: '))
print(f'Результат: {calc(num1, num2)}')
