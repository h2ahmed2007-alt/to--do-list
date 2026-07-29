import os

FILENAME = "tasks.txt"



def load_tasks():
    tasks = []
    if os.path.exists(FILENAME) if hasattr(os, "path") else os.path.exists(
        FILENAME
    ):
        with open(FILENAME, "r", encoding="utf-8") as file:
            for line in file:
                task = line.strip()
                if task:
                    tasks.append(task)
    return tasks
def save_tasks(tasks):
    with open(FILENAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(f"{task}\n")



tasks = load_tasks()
print(f" welcome at LIGHTING MCQUEEN'S TO-DO LIST!")
while True:
    print("1.ADD TASK\n 2.VIEW MY TO-DOLIST\n 3.MARK TASK AS DONE\n 4.REMOVE TASK\n 5.QUIT")
    choice = input("Enter your choice: ")
    if choice == "1":
        task = input("Enter what you want to add: ")
        tasks.append({"task":task,"status":"pending"})
        save_tasks(tasks)
        print(f"Task '{task}' completely added.")
    elif choice == "2":
        if len(tasks) ==0:
            print("Your to-do list is empty.")
        else:
            print(f"YOUR TO-DO LIST:")
            for task in tasks :
                print (task)
    elif choice == "3":
        if len(tasks) ==0:
            print("Your to-do list is empty.")
        else:
            num=int(input( "enter num of ur compplete task: "))
            if 1<= num<=len(tasks):
                if "[done]" not in tasks[num-1]:
                    tasks[num-1]["status"]="done"
                    save_tasks(tasks)
                    for task in tasks :
                         print (task)
                else :
                    print("task is already done")
    elif choice == "4":
        if len(tasks) ==0:
                    print("Your to-do list is empty.")
        else:
            num=int(input( "enter num to remove: "))
            if 1<= num<=len(tasks):
                del tasks[num-1]
                save_tasks(tasks)
                print("task removed")
            else :
                print("task is not exist")
    elif choice == "5":
        print(" good bye!")
        break




            
    



            
    





