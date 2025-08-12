# tasktracker.py

class Task:
    def __init__(self, title, description="", status="Pending"):
        self.title = title
        self.description = description
        self.status = status

    def __str__(self):
        return f"{self.title} - {self.status}"

class TaskTracker:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, description=""):
        task = Task(title, description)
        self.tasks.append(task)
        print(f"Task '{title}' added.")

    def list_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return
        print("Tasks:")
        for idx, task in enumerate(self.tasks, start=1):
            print(f"{idx}. {task.title} - {task.status}")

    def mark_done(self, task_number):
        if 0 < task_number <= len(self.tasks):
            self.tasks[task_number - 1].status = "Completed"
            print(f"Task {task_number} marked as completed.")
        else:
            print("Invalid task number.")

    def delete_task(self, task_number):
        if 0 < task_number <= len(self.tasks):
            removed = self.tasks.pop(task_number - 1)
            print(f"Task '{removed.title}' deleted.")
        else:
            print("Invalid task number.")

def main():
    tracker = TaskTracker()

    while True:
        print("\nTask Tracker Menu:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description (optional): ")
            tracker.add_task(title, description)

        elif choice == '2':
            tracker.list_tasks()

        elif choice == '3':
            try:
                task_num = int(input("Enter task number to mark as completed: "))
                tracker.mark_done(task_num)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '4':
            try:
                task_num = int(input("Enter task number to delete: "))
                tracker.delete_task(task_num)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '5':
            print("Exiting Task Tracker. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()