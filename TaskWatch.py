import sys
import json
import os

if os.path.exists("todo.json"):
    with open("todo.json", "r", encoding="utf-8") as file:
        todo = json.load(file)
else:
    todo = []

def TaskWatch():
    print("\033c", end="")
    print("========================= TaskWatch =========================")
    print("TASKS:")
    def to_do_task():
        for numbering, todo_numbering in enumerate(todo, start=1):
            print(f"{numbering}. {todo_numbering}")
    to_do_task()
    print(" ")
    print(f"Total Tasks: {len(todo)}")
    print("Available Actions:")
    print("a-[Add New Task]   d-[Delete Task] e-[Edit Task Name]")
    print("s-[Save Task List] q-[Quit]")
    actiontask = str(input(">>> ").lower())

    if actiontask == "a":
        print("Add New Task")
        newtask = str(input(">>> "))
        todo.append(newtask)
        TaskWatch()
    if actiontask == "d":
        print("Remove Task")
        print("Please input task number (numbering starts at 1)")
        remtask_input = int(input(">>> "))
        remtask = remtask_input - 1
        todo.pop(remtask)
        TaskWatch()
    if actiontask == "e":
        print("Edit Task Name")
        print("Please input task number (numbering starts at 1)")
        edittask_input = int(input(">>> "))
        edittask = edittask_input - 1
        def edit_work():
            if edittask > len(todo):
                TaskWatch()
            if edittask < len(todo):
                print("Type in new name of task")
                tasknewname = str(input(">>> "))
                todo[edittask] = tasknewname
                TaskWatch()
            if edittask < 0:
                TaskWatch()
        edit_work()
    if actiontask == "q":
        def endthis():
            sys.exit(0)
        print("\033c", end="")
        endthis()
    if actiontask == "s":
        with open("todo.json", "w", encoding="utf-8") as file:
            json.dump(todo, file, indent=4)
        TaskWatch()
    else:
        TaskWatch()

TaskWatch()
