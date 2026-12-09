types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

tickets_by_type = {}

# Функция удаления дубликатов из списков с тикетами
def remove_duplicates(tickets):
    for key, value in tickets.items():
        for ticket in value:
            for i in range(key + 1, len(tickets) + 1):
                if ticket in tickets[i]:
                    tickets[i].remove(ticket)
    return tickets

# Функция связывания уровня критичности со списком уникальных тикетов
def link_tickets_types(tickets, types):
    for key in types:
        tickets_by_type[types[key]] = remove_duplicates(tickets)[key]

    return tickets_by_type

print(link_tickets_types(tickets, types))