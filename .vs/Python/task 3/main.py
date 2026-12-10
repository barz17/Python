# a = 2
# while a < 7:
#     a += 1
#     print(a)

# my_string_1 = "Привіт світ"
# my_string_2 = "інший чфыавыавыав рядок"
# i = 0
# while len(my_string_1) < 40:
#     my_string_1 += my_string_2[i]
#     i += 1


# print(f"{my_string_1 = }")


# while True:
#     my_string_1 = input("Введіть рядок: ")
#     if my_string_1 == "exit":
#         print ("дяукую за використання програми")
#         break
#     print(f"Ви ввели рядок: {my_string_1}")
# print("Програма завершила роботу")



# numbers = [i for i in range(20)]
# print (numbers)


# sum = 0
# count = 0
# for i in range(100):
#     if i % 3 == 0:
#         sum += i
#         count += 1
# avg = sum / count
# print(f"Середнє арифметичне дорівнює: {avg}")




# for i in range(20):
#     print(f"{i = }")
#     for j in range(2):
#         print(f"{j = }")
#         if j > 3:
#             break
#     break

# while True:
    # number = input("Введіть число: ")
    # if not number.isdigit() or int(number) < 1 or int(number) > 1000:
    #     print("Введено число поза межами діапазону. Спробуйте ще раз.")
    #     continue
    # number = int(number)
    # if number < 10:
    #     name = "Одноцифрове"
    # elif number < 100:
    #     name = "Двоцифрове"
    # else:
    #     name = "Трицифрове"
    # is_odd = True if number % 2 != 0 else False
    # print(f"Число {"парне" if not is_odd else 'непарне'} {name.lower()}")


# a = int(input("Введіть початок діапазону: "))
# b = int(input("Введіть кінець діапазону: "))
# multiple = 1
# for i in range(a, b + 1):
#     multiple *= i
# print(f"добуток чисел від {a} до {b}: {multiple}")







# name = '\'назва компанії\t ім\'я"'

# name = name.replace('а', 'б').replace('\\t', '')
# print(name)


# my_string = "asdfdaf"\
# "dafdafdd"\
# "fdsfdfdsf"

# print(my_string)

# my_string = "asdfdaf"
# my_string = str(my_string)
# print(type(my_string))

# number = 10
# text = "hello"
# new_string = text + " = " + str(number)
# print(new_string)

# my_list = [1, 2, 3, 4, 5]
# # for i in my_list:
# #     print ("el of list: ", i)

# my_string = str(my_list)
# # for char in my_string:
# #     print ("el of string: ", char)

# new_list = list(my_string)

# print(new_list)

# my_string = "hello word!"
# # print(my_string[2:-3])
# my_string_copy = my_string
# print(my_string_copy)


# count = 10

# my_char = "-" * count
# my_char2 = my_char * 2

# print(my_char * 5)


# Створіть програму, яка приймає від користувача два рядки та виводить повідомлення, де більше символів.
# string_1 = input("Введіть перший рядок: ")
# string_2 = input("Введіть другий рядок: ")
# if  len(string_1) > len(string_2):
#     print(f"Перший рядок довший. Він містить {len(string_1)} символів.")
# elif len(string_1) < len(string_2):
#     print(f"Другий рядок довший. Він містить {len(string_2)} символів.")
# else:
#     print("Рядки однакової довжини.")




# Написати програму, яка зчитає 3 числа (a, b, c) та порахує скільки чисел лежить між “a” i “b”, які діляться на “с”


# a = int(input("Введіть перше число (a): "))
# b = int(input("Введіть друге число (b): "))
# c = int(input("Введіть дільник (c): "))
# count = 0
# numbers = []

# for i in range (a, b+1):
#     if i % c == 0:
#         count +=1
#         numbers.append(i)

# print(count)
# print(numbers)




# password = input("Введіть пароль: ")
# if len(password) < 6:
#     print("Пароль занадто короткий. Мінімальна довжина - 6 символів.")
#     quit()
# if len(password) > 9:
#     print("Пароль занадто довгий. Максимальна довжина - 9 символів.")
#     quit()
# if "password" in password.lower():
#     print("Пароль не може містити слово 'password'.")
#     quit()

# is_digit = False
# is_char = False
# for char in password:
#     if char.isdigit():
#         is_digit = True
#     else:
#         is_char = True
#     if is_digit and is_char:
#         print("Пароль прийнято.")
#         quit()




# if name == 'назва компанії ім\'я"':
#     name = '\'назва компанії\r ім\'я"'
#     print(name)



