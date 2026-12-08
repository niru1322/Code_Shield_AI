"""Simple task manager sample."""
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add(self, task):
        if task:
            self.tasks.append(task)

    def completed(self):
        result = []
        for task in self.tasks:
            if task.get("done"):
                result.append(task)
        return result
