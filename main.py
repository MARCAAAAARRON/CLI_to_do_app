import json
# tasks = {
#     'name':[],
#     'description':[],
#     'type':[],
#     'completed':[]
# }
FILE_NAME = 'task.json'

def load_task():
    global tasks
    try:
        with open(FILE_NAME, 'r')as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []

def save_task():
    with open(FILE_NAME, 'w')as file:
        json.dump(tasks, file, indent=4)
        print('Successfully saved')
tasks = []
# tas_k_name = ''
def display_tasks():
    if tasks != []:
        for index, task in enumerate(tasks, start=1):
            status = "completed" if task["completed"] else "not completed"

            print(f"{index}. {task['name']}")
            print(f"Description: {task['description']}")
            print(f"Type: {task['type']}")
            print(f"Status: {status}")
            print()
    else:
        print("No tasks found")

def add_task():
    tasks.append({'name': input('Enter Task Name: '),
                  'description': input('Enter Task Description: '),
                  'type': input('Enter Task Type: '),
                  'completed': False})
def remove_tasks():
    while True:
        delete_choice = int(input('Enter the number that you want to delete:'))
        if 1 <= delete_choice <= len(tasks):
            tasks.pop(delete_choice - 1)
            print()
            print('Task deleted')
            print()
            break
        else:
            print('Invalid task number')
# def complete_tasks():
#     while True:
#         complete_choice = int(input('Enter the number that you want to complete:'))
#
#
#
#         if 1 <= complete_choice <= len(tasks):
#             tasks[complete_choice - 1]['completed'] = True
#             print('Task completed')
#             break
#         else:
#             print('Invalid task number')

def toggle_task():
    display_tasks()

    if not tasks:
        return

    while True:
        try:
            toggle_choice = int(input("Enter task number to toggle: "))
            if 1 <= toggle_choice <= len(tasks):
                tasks[toggle_choice - 1]["completed"] = not tasks[toggle_choice - 1]["completed"]
                print("Task status updated!")
                break
            else:
                print("Invalid task number")
        except ValueError:
            print("Please enter a valid number")


load_task()
while True:
    print()
    print('=====To=Do=App====')
    print('=1. Add Task     =')
    print('=2. View Tasks   =')
    print('=3. Delete Task  =')
    print('=4. Complete Task=')
    print('=5. Exit         =')
    print('==================')
    print()
    try:
        choice = int(input('Enter your choice:'))
        if choice == 1:
            add_task()
            save_task()


            display_tasks()

        elif choice == 2:

            print('== View Tasks ==')
            print()
            # for task in enumerate(tasks, 1):
            #     print(task)
            display_tasks()
        elif choice == 3:
            display_tasks()
            print()
            remove_tasks()
            save_task()
            display_tasks()

        elif choice == 4:
            toggle_task()
            save_task()
            display_tasks()
            print()

        elif choice == 5:
            break
        else:
            print('Invalid Choice')
            continue
    except ValueError:
        print('Invalid choice: You must enter a number.')
        continue


