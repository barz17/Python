s = input("Введи рядок: ")
for d in "0123456789":
    s = s.replace(d, "")
print(s)




surname = input("Введи прізвище: ").lower()
best_letter = ""
best_count = 0

for ch in surname:
    if ch != " " and ch != "-":
        cnt = surname.count(ch)
        if cnt > best_count:
            best_count = cnt
            best_letter = ch

print("Найчастіша літера:", best_letter, best_count)