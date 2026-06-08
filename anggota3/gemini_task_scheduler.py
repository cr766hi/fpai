import heapq
import datetime

class Task:
    """Represents a task with a priority and description."""
    def __init__(self, priority, description):
        self.priority = priority
        self.description = description
        self.created_at = datetime.datetime.now()

    def __lt__(self, other):
        # Heapq is a min-heap; lower integer value means higher priority
        return self.priority < other.priority

class TaskScheduler:
    """Manages tasks using a priority queue."""
    def __init__(self):
        self.task_queue = []

    def add_task(self, priority, description):
        """Adds a task to the scheduler."""
        task = Task(priority, description)
        heapq.heappush(self.task_queue, task)
        print(f"Task added: '{description}' with priority {priority}")

    def run_next_task(self):
        """Processes the highest priority task."""
        if self.task_queue:
            task = heapq.heappop(self.task_queue)
            print(f"Processing: '{task.description}' (Priority: {task.priority})")
        else:
            print("No tasks in queue.")

    def list_pending_tasks(self):
        """Displays all pending tasks sorted by priority."""
        print("\n--- Pending Tasks ---")
        if not self.task_queue:
            print("Queue is empty.")
        else:
            # Sorted to display without modifying the heap
            for task in sorted(self.task_queue):
                print(f"[{task.priority}] {task.description}")
        print("---------------------\n")


if __name__ == "__main__":
    scheduler = TaskScheduler()

    # Demonstration
    scheduler.add_task(3, "Send email")
    scheduler.add_task(1, "Fix critical bug")
    scheduler.add_task(2, "Update documentation")
    
    scheduler.list_pending_tasks()
    
    scheduler.run_next_task()
    
    scheduler.list_pending_tasks()