class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "done": False})

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True

    def __str__(self):
        text = ""
        for i, t in enumerate(self.tasks):
            status = "✓" if t["done"] else "✗"
            text += f"{i}. {t['task']} [{status}]\n"
        return text.strip()


todo = TodoList()
todo.add_task("Dars qilish")
todo.add_task("Sport")
todo.complete_task(1)
print(todo)
