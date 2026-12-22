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


# def large_numbers(numbers: list)


# number = 10
# print(number)
# number = 20
# print(number)
# number += 5
# # print(number)
# number = 15
# print(f"число до функції = {number}")

# def change_number():
#     number = 20
#     print(f"число після функції = {number}")

# change_number()
# print(f"Число після функції = {number}")

global_number = 10


def enclose_scope():
    enclose_number = 15

    def local_scope():
        local_number = 20

# print()
# import random
# print(random.random)



# def calc(a=7, b=5):
#     return a + b


# sum_numbers = calc()
# print(sum_numbers)

# def calc(*numbers):
#     result = 0
#     for number in numbers:
#         result += number

#     return result

# result = calc(2,4365,75,87,876,5,346,5,87,98,3,65)
# print(result)


# def test_func(**kwargs):
    # print(kwargs)
    # for key, value in kwargs.items():
        # print(f"Змінна під назвою{key} та її значення {value}")
# 
# test_func(a = 2, b = 5, c= 257, d = 5, name = "alex")
# 
# def text_func(a, b
#, *args, c = 5, d = 8, **kwargs):
    # pass

# 
# text_func(1,2,3,4)
# Написати функцію, яка приймає список чисел та повертає суму квадратів цих чисел.

# def af(numbers: list[int]):
#     result = 0
#     for number in numbers:
#         if str(number).isdigit():

#             result += number * number

#     return result
# result = af([1,3,7,1,bool])
# print(result)

# def reverse_text(text: str) -> str:
#     return text[::-1]

# def af(number: int):
#     result = 1
#     while number > 1:
#         result *=number
#         number -= 1

#     return result
# result = af(1000)
# print(result)



# def af(name: str, guests: int = 2):
#     if guests < 1:
#         return "кількість гостей має бути не менше одного"
#     return f"столик на прізвище {name} заброньовано на {guests} осіб"

# print(af("Дончук", 4))



# def a_plus_b(a, b):
#     return a + b

# result = 5 + (lambda a, b: a + b)(3, 4)
# print(result)
# func = (lambda a: a* a )(6)
# print(func)

# func = lambda x, y: (x + y) / 2
# print(func(9, 5))


# def my_func(x,y):
#     return (x + y)/ 2

# func = lambda c: c +273

# import math

# func = lambda a, b: math.sqrt(math.pow(a, 2) + math.pow(b, 2))
# print(func(3,4))
# func = lambda a, b: a%b == 0
# print(func(12,3))

# func = lambda a: a % 400 == 0 if a % 100 == 0 else a % 4
# print(func(203000))


func = lambda a, b: a if a > b else b
print (func(5,3))