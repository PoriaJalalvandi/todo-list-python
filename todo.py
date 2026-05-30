import csv


class Task:
    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority

    def __str__(self):
        return f"[{self.priority.upper()}] {self.name} - {self.description}"


class ToDoList:
    def __init__(self):
        self.tasks = []
        self.load_from_csv()

    def add_task(self, task):
        self.tasks.append(task)
        self.save_to_csv()

    def remove_task(self, name):
        for task in self.tasks:
            if task.name == name:
                self.tasks.remove(task)
                self.save_to_csv()
                break

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found")
        else:
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. [{task.priority.upper()}] {task.name} - {task.description}")

    def save_to_csv(self):
        with open("tasks.csv", 'w', newline='') as file:
            writer = csv.writer(file)
            for task in self.tasks:
                writer.writerow([task.name, task.description, task.priority])

    def load_from_csv(self):
        try:
            with open("tasks.csv", "r", newline="") as file:
                reader = csv.reader(file)
                for row in reader:
                    task = Task(row[0], row[1], row[2])
                    self.tasks.append(task)
        except FileNotFoundError:
            pass


def main():
    todo_list = ToDoList()

    while True:
        print("\n=== To-Do List Menu ===")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter task name: ")
            description = input("Enter task description: ")
            priority = input("Enter task priority (high / medium / low): ")

            task = Task(name, description, priority)
            todo_list.add_task(task)
            print("Task added successfully.")

        elif choice == "2":
            name = input("Enter task name to remove: ")
            todo_list.remove_task(name)
            print("Task removed if it existed.")

        elif choice == "3":
            todo_list.view_tasks()

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
