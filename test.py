from tracemalloc import take_snapshot

# tasks = ['eating', 'sleeping', 'cooking']
#
# def display_tasks():
#     for index, task in enumerate(tasks, start=1):
#         print(f'{index}. {task}')
#
# display_tasks()
tasks = {
    'name': [],
    'description': [],
    'type': [],
}


name = input('Enter the task name:')
description = input('Enter the task description:')
task_type = input('Enter the task type:')

tasks['name'].append(name)
tasks['description'].append(description)
tasks['type'].append(task_type)

for index in range(len(tasks['name'])):
    print(f'{index + 1}. {tasks["name"]}'
          f'\nDescription: {tasks["description"]}'
          f'\nType: {tasks["type"]}')

# print(tasks)

if tasks['completed'] is True:
    print('Task completed')
else:
    print('Task not completed')




