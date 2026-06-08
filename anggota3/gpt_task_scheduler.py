class TaskScheduler:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        self.tasks.append({
            "title": title,
            "completed": False
        })

    def mark_completed(self, task_number):
        if task_number < 1 or task_number > len(self.tasks):
            print("Invalid task number.")
            return

        self.tasks[task_number - 1]["completed"] = True
        print("Task completed.")

    def display_pending_tasks(self):
        pending_tasks = [
            task for task in self.tasks
            if not task["completed"]
        ]

        if not pending_tasks:
            print("No pending tasks.")
            return

        print("\nPending Tasks")
        print("-" * 25)

        for index, task in enumerate(pending_tasks, start=1):
            print(f"{index}. {task['title']}")


def main():
    scheduler = TaskScheduler()

    while True:
        print("\n1. Add Task")
        print("2. Complete Task")
        print("3. View Pending Tasks")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == "1":
            scheduler.add_task(input("Task title: "))

        elif choice == "2":
            scheduler.display_pending_tasks()
            task_number = int(input("Task number: "))
            scheduler.mark_completed(task_number)

        elif choice == "3":
            scheduler.display_pending_tasks()

        elif choice == "4":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()