new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']

# 1. Перенести task_005 из new_tasks в completed_tasks в одно действие
completed_tasks.append(new_tasks.pop())
print(completed_tasks)

# 2. Удалить task_007 из new_tasks
new_tasks.remove('task_007')
print(new_tasks)

# 3. Вывести на экран последнюю задачу из new_tasks
print(new_tasks[len(new_tasks)-1])