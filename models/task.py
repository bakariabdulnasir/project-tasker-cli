from .base import BaseModel

class Task(BaseModel):
   

    def __init__(self, title, assigned_to):
        super().__init__()
        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to

    def complete(self):
        self.status = "Completed"

    def __str__(self):
        return f"{self.title} [{self.status}]"