tasks = []

def add_task():
    pass

def mark_task_as_done():
    pass

def remove_task():
    pass

def view_tasks():
    for n, task in enumerate(tasks):
        print(f"{n+1} : {task}")


def main():
    while True:
        print("\nOptions: add / mark as done / remove / show / quit")
        choice = input("Enter choice: ").strip().lower()
        
        if choice == "add":
            task = input("Enter task: ")
            add_task(task)
        if choice == "mark as done":
            task = input("Enter task: ")
            mark_task_as_done(task)
        if choice == "remove":
            task = input("Enter task: ")
            remove_task(task)
        elif choice == "show":
            view_tasks()
        elif choice == "quit":
            break
        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()