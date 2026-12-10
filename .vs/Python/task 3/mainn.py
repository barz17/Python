
# count = string.count("f", 0,)
# print(count)

# clean_string = string.strip("f")
# # new_string = string.capitalize()
# print(clean_string)

# new_string = string.title()
# print(new_string)

# new_string = string.swapcase()
# print(new_string)
# position = string.rfind("A",0,20)
# count = string.count("A",0,20)
# print(count)
# print(position)

# strings = string.split()
# print(strings)
# new_string = "|".join(strings)
# print(new_string)

# string = "fda fdAfgAaGd" \
#  " sAS hgfdh"
# new_string = string.replace("A", "B", 1)
# print(new_string)

# count_1 = input("Введіть свій вік: ")
# name = input("Введіть своє ім'я: ")
# # my_string = f"Тебе звати {name}, тобі {count} років"
# print(my_string)


# --------------------------------------------------
# |  №  |Товар               | Кількість|  Вартість|
# --------------------------------------------------
# |  0  |Апельсин            |         6|        15|
# |  1  |Лимон               |         8|       367|
# |  2  |Картопля            |        10|        80|
# --------------------------------------------------

# delimeter = "-" * 45
# template = "|{:^5}|{:<15}|{:>10}|{:>10}|"
# head = ["№", "Товар", "Кількість", "Вартість"]
# products = [
#     ("Апельсин", 6, 15),
#     ("Лимон", 8, 367),
#     ("Картопля", 10, 80)
# ]

# print(delimeter)
# print(template.format(*head))
# print(delimeter)

# for i, product in enumerate(products):
#     print(template.format(i, *product))
# print(delimeter)



a = 5.34526
text = "{:0.2}".format(a)
print(text)