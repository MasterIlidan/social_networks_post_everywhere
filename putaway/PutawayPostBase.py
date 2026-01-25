from abc import ABC, abstractmethod
import Post
class PutawayPostBase(ABC):
    @abstractmethod
    def check(self, post: Post.Post):
        pass
        print("check", post)