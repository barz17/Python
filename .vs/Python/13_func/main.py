# def print_text(text: str):
#     print(text)

# print_text(45)

# def sum_numbers(a, b=2):
#     print(a + b)

# sum_numbers(5)  


# def text(a, b):
#     print(a + b)

# # text("Hello ","i'm good")
# def sum_numbers(a, b, c, d):
#     print(f"{a = }, {b = }, {c = }, {d = }")
#     print(a + b + c + d)

# # sum_numbers(1, 2, d=4, c=3)

# def print_fig(a:int, b:int):
#     print("*" * a)
#     for _ in range(b-2):
#         print("*" + " " * (a-2) + "*")
#     print("*" * a)

# print_fig(8, 10)
# print_fig(3,3)

# def buh_oper(many: float):
#     result = many - 1000
#     result -= 400
#     result -= 1500
#     return result
# print(buh_oper(2500))


# def large_numbers(a, b, c):
#     if a > b and a > c:
#         return f"Наибольшее число: {a}"
#     elif b > a and b > c:
#         return f"Наибольшее число: {b}"
#     elif c > a and c > b:
#         return f"Наибольшее число: {c}"
#     else:
#         return "Все числа равны"
# result = large_numbers(5, 10, 3)
# print(result)


def large_numbers(numbers: list)