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

#я не знаю як по іншому(



maxi = lambda a, b, c: max(a,b,c)

print(maxi(3,6,1))