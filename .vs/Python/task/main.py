text = "рядок з кількох слів, розділених пробілами"

words = text.split()

for index, word in enumerate(words, start=1):
    print(f"{index}: {word}")



items = ["яблоко", "банан", "яблоко", "апельсин", "банан", "груша"]

unique_items = []
first_indices = []

for index, item in enumerate(items):
    if item not in unique_items:
        unique_items.append(item)
        first_indices.append(index)

print("унікальні елементи:", unique_items)
print("індекси перших входжень:", first_indices)




continents = ["северная Америка", "южная Америка"]

eastern_continents = ["Евразия", "Африка", "Австралия", "Антарктида"]

continents.extend(eastern_continents)

continents.sort()

print("все материки по алфавиту:", continents)


students = [
    ["Андрей", "Коваленко"],
    ["Мария", "Шевченко"],
    ["Андрей", "Бондаренко"],
    ["Елена", "Ткаченко"],
    ["Андрей", "Мельник"]
]

count = 0

for student in students:
    if student[0] == "Андрей":
        count += 1

print(f"Количество студентов с именем Андрей: {count}")