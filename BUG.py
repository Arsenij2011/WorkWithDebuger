import random

operators = {'-', '+', '*', '/'}
score = 0
while True:
    n1 = random.randint(1,100)
    n2 = random.randint(1,100)
    operator = random.choices(operators)
    if operator == '-':
        result = n1 - n2

    elif operator == '+':
        result = n1 + n2
    elif operator == '*':
        result = n1 * n2

    elif operator == '/':
        print("Ответ округли до двух знаков после запятой, если получается дробь")


    user_result = input(f"{n1} {operator} {n2} = ")
    if user_result == result:
        score += 1
        print(f"Правильно👍\nОчки: {score}")
    else:
        score -= 1
        print(f'Неправильно(\nОчки: {score}')