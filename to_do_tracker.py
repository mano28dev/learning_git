tasks = {}

def add_task(task_id:int, task:str):
    tasks[task_id] = [task, 0]

def mark_task_as_done(task_id:int):
    tasks[task_id] = [tasks[task_id][0], 1]

def remove_task(task_id:int):
    del tasks[task_id]

def view_tasks():
    for k, v in tasks.items():
        print(f"TASK ID : {k} || TASK : {v[0]} || STATUS : {'Done' if v[1] else "Not done"}")


def main():
    task_number = 1
    while True:
        print("\nOptions: add / mark as done(mad) / remove / view / quit")
        choice = input("Enter choice: ").strip().lower()
        
        if choice == "add":
            task = input("Enter task: ")
            add_task(task_number, task)
            task_number += 1
        elif choice == "mad":
            task = int(input("Enter task id: "))
            mark_task_as_done(task)
        elif choice == "remove":
            task = input("Enter task id: ")
            remove_task(task)
        elif choice == "view":
            view_tasks()
        elif choice == "quit":
            break
        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()