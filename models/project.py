from .base import BaseModel

class Project(BaseModel):
    
    def __init__(self, title, description, due_date):
        super().__init__()
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task.id)

    def __str__(self):
        return f"{self.title} - Due: {self.due_date}"