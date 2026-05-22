
import sqlite3


connection = sqlite3.connect('data.db')
cursor = connection.cursor()



cursor.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT NOT NULL,
    type TEXT NOT NULL,
    completed INTEGER NOT NULL
)
''')
connection.commit()


def display_tasks():


    cursor.execute('SELECT * FROM tasks')

    tasks = cursor.fetchall()

    if not tasks:
        print('No tasks found')
        return

    for task in tasks:
        task_id = task[0]
        name = task[1]
        description = task[2]
        task_type = task[3]
        completed = task[4]

        status = 'completed' if completed else 'not completed'

        print(f'Task {task_id}: {name}')
        print(f'Description: {description}')
        print(f'Type: {task_type}')
        print(f'Status: {status}')

        print()
def add_task():

    name = input("Enter task name: ")
    description = input("Enter task description: ")
    task_type = input("Enter task type: ")

    cursor.execute("""INSERT INTO tasks ( name , description , type , completed ) VALUES (?, ?, ?, ?)""",(name, description, task_type, 0))

    connection.commit()

    print("Task added successfully")
def remove_tasks():
    display_tasks()

    try:
        task_id = int(input("Enter task id: "))



        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

        if cursor.rowcount == 0:
            print("Task does not exist")
        else:
            connection.commit()
            print("Task removed successfully")
    except ValueError:
        print('Invalid input')

def toggle_task():
    display_tasks()
    try:
        task_id = int(input('Enter task id: '))

        cursor.execute("""Select completed from tasks where id = ?""", (task_id,))

        result = cursor.fetchone()

        if result is None:
            print('Task not found')
            return

        current_status = result[0]

        new_status = 0 if current_status else 1

        cursor.execute("""UPDATE tasks 
                        SET completed =? 
                        WHERE id = ?""", (new_status, task_id)
                       )

        connection.commit()
        print('Task updated')
    except ValueError:
        print('Invalid input')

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



            display_tasks()

        elif choice == 2:

            print('== View Tasks ==')
            print()

            display_tasks()
        elif choice == 3:
            display_tasks()
            print()
            remove_tasks()

            display_tasks()

        elif choice == 4:
            toggle_task()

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


