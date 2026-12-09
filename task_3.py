world_champions = {
    2002: 'Бразилия',
    2008: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}

# 1. Добавить в словарь новый элемент
world_champions[2022] = 'Аргентина'

# 2. Вывести на экран всех чемпионов в формате 'год - страна'
for key, value in world_champions.items():
    print(key, ' - ', value)

# 3. Проверить, выигрывала ли Италия в 21 веке
country = 'Италия'
is_country_champion = False

for value in world_champions.values():
    if value == country:
        is_country_champion = True
        break

if is_country_champion:
    print('Италия становилась чемпионом мира по футболу в 21 веке!')
else:
    print('Италия не выигрывала чемпионат мира по футболу в 21 веке.')
    