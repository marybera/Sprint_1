time_list = '1h 45m,360s,25m,30m 120s,2h 60s'
minutes_sum = 0

for time_span in time_list.split(','):
    for time_value in time_span.split():
        if 'h' in time_value:
            minutes_sum += int(time_value.replace('h', '')) * 60
        if 'm' in time_value:
            minutes_sum += int(time_value.replace('m', ''))
        if 's' in time_value:
            minutes_sum += int(time_value.replace('s', '')) // 60

print('Общее количество минут: ' + str(minutes_sum))        