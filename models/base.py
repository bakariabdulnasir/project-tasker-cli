import uuid
from datetime import datetime

class BaseModel:
   
    def __init__(self):
        self._id = str(uuid.uuid4())
        self.created_at = datetime.now().isoformat()

    @property
    def id(self):
        return self._id

    def to_dict(self):
        return self.__dict__