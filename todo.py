tasks=[]
def show_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for i,task in enumerate(tasks,start=1):
        status="Done" if task["done"] else "Pending"
        print(f"{i}.{task['title']} [{status}]")
def add_task():
    title=input("Enter task:").strip()
    if title=="":
        print("Task cannot ne empty.")
        return
    tasks.append({"title":title,"done":False})
    print("Task added.")
def complete_task():
    show_tasks()
    try:
        number=int(input("Task number to mark as done."))
        tasks[number-1]["done"]=True
        print("Task marked as done.")
    except(ValueError,IndexError):
        print("Invalid task number.")
def delete_task():
    show_tasks()
    try:
        number=int(input("Task number to delete:"))
        removed=tasks.pop(number-1)
        print("Deleted:",removed["title"])
    except(ValueError,IndexError):
        print("Invalid task number")
while True:
    print("\n--- To-Do List---")
    print("1.View tasks")
    print("2.Add task")
    print("3.Mark task as done")
    print("4.Delete task")
    print("5.Exit")
    choice=input("Choose an option:")
    if choice=="1":
        show_tasks()
    elif choice=="2":
        add_task()
    elif choice=="3":
        complete_task()
    elif choice=="4":
        delete_task()
    elif choice=="5":
        print("Goodbye!")
        break
    else:
        print("Please choose 1-5.")