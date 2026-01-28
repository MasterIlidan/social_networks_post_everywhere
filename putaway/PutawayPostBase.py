from abc import ABC, abstractmethod
from Post import Post
class PutawayPostBase(ABC):
    @abstractmethod
    def check(self,
              *post: Post):
        pass
    @abstractmethod
    async def post(self,
             *post: Post):
        pass