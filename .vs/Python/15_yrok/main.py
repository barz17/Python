# numbers = [2,4,1,5,9,14]
# new_numbers = []
# for number in numbers:
#     new_numbers.append(number +10)

# new_numbers = list(map(lambda x: x + 10, numbers))

# new_numbers = [number + 10 for number in numbers]

# def my_func(x):
#     x += 10
#     x/= 8
#     x **= 2
#     return x

# new_numbers = list(map(my_func, numbers))
# print(new_numbers)

# numbers = [-7, 2, 5, 1, -63, 34]
# new_numbers = []
# for number in numbers:
#     if number > 0:
#         new_numbers.append(number)
# new_numbers = list(filter(lambda x: x > 0, numbers))

# def my_func(number):
#     number += 10
#     return number > 0

# new_numbers = list(filter(my_func, numbers))

# print(new_numbers)

# strings = ["Алло", "Привіт", "Як справи", "завтра в шКолУ"]
# new_strings = list(map(lambda s: s.upper(), strings))
# print(new_strings)





# products = ["Table", "CHAIR", "Desk", "SHELF"]
# new_products = list(map(lambda s: s.capitalize(), products))
# print(new_products)


# numbers = [34, -2, 0, 39, -8, 42, -99]
# result = list(filter(lambda x: x < 0, numbers))
# print(result)


# string_numbers = ["4", "11", "-20", "39", "0"]
# int_list = list(map(lambda x: int(x), string_numbers))
# new_numbers = []
# for s_number in string_numbers:
#     s_number = int(s_number)
#     s_number += 10
#     new_numbers.append(s_number)
# print(int_list)




numbers = [3]
s_numbers = list(map(lambda x: x**3, numbers))
print(s_numbers)

multiple = lambda a, b: a % b == 0 and b != 0
pairs = [(20, 4), (4, 20), (14, 5), (12, 12)]
for a, b in pairs:
    if a % b == 0:
        print(f"{a} кратне {b}")
    elif a % b != 0:
        print(f"{a} не кратне {b}")

average = lambda a, b: (a + b) / 2
pairs = [(4, 6), (10, 15), (-4, 10)]
for a, b in pairs:
    print(f"{a} + {b} / 2 = {average(a, b)}")


c_to_f = lambda c: c * 9 / 5 + 32
f_to_c = lambda f: (f - 32) * 5 / 9

print(c_to_f(0))
print(c_to_f(100))
print(c_to_f(20))

print(f_to_c(32))
print(f_to_c(212))
print(f_to_c(68))


hypotinuse = lambda a, b: (a**2 + b**2)**0.5
test = [(3, 4),(6, 8),(5, 12),(1, 1)]
for a, b in test:
    print(f"катети {a}, {b} гипотенуза = {hypotinuse(a,b)}")



year = lambda a: a % 4 == 0 and a % 100 != 0 or a % 400 == 0
s = [2024, 2026, 1900, 2000]
for a in s:
    if a % 4 == 0 and a % 100 != 0 or a % 400 == 0:
        print(f"{a} високосний")
    else:
        print(f"{a} не високосний")



maxi = lambda a, b, c: max(a,b,c)

print(maxi(3,6,1))

# s_numbers = list(filter(lambda x: x>0, numbers))
# print(s_numbers)

# new_numbers_2 = list(map(lambda x: x ** 2, numbers))
# print(new_numbers_2)
# # ss_numbers = list()
# # for n in numbers:
# #     s_numbers.append(n**2)
# #     print(s_numbers)



# names = ["Alkes", "faga", "kiia"]
# clean_names = list(map(lambda s: s.strip(), names))
# names = list(map(lambda s: s.title(), clean_names))
# print(names)

# words = ["anna","anna", "aNna", "cat", "DOg"]








