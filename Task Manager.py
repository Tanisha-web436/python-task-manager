print("MY PRODUCTIVITY MANAGER")
print("Welcome to your Task Manager!")

tasks=["Mantain a healthy diet"," Exercise regularly"," Practice programming languages ","Prepare for internships","Complete college assignments","Attend college regularly","Improve communication skils"]

print("My Daily Goals:")

for number,task in enumerate(tasks,start=1):
    print(f"{number}.{task}")


print("Your updated task list:")

for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")
while True:
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Exit")
    print("4.Delete Task")

    choice = input("Choose an option: ")

    if choice == "1":
        for number, task in enumerate(tasks, start=1):
            print(number, task)

        
    elif choice == "2":
        new_task = input("Enter new task: ")
        priority = input("Enter priority (High/Medium/Low): ")
        tasks.append(new_task + " - " + priority)
        print("Task added!")

    elif choice == "3":
        print("Thank you for using Task Manager!")
        
    elif choice=="4":
        number = int(input("Enter task number: "))
    if 1<=number<=len(tasks):
        tasks.pop(number-1)
        print("Task deleted!")
    else:
        print("Inavlid task number")