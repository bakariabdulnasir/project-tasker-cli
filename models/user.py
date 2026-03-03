from .base import BaseModel

class User(BaseModel):
    

    def __init__(self, name, email):
        super().__init__()
        self.name = name
        self.email = email
        self.projects = []

    def add_project(self, project):
        self.projects.append(project.id)

    def __str__(self):
        return f"{self.name} ({self.email})"