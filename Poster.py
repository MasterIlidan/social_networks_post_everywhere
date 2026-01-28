from PutawayTask import PutawayTask as PutawayTask
from appTypes.SupportedPlatforms import SupportedPlatforms
from putaway.PutawayPostBase import PutawayPostBase
from putaway.TelegramPutawayPost import TelegramPutawayPost
from putaway.XPutawayPost import XPutawayPost


class Poster:
    tasks: list[PutawayTask] = []
    telegram_poster: PutawayPostBase = TelegramPutawayPost()
    x_poster: PutawayPostBase = XPutawayPost()
    def __init__(self, tasks: list[PutawayTask]):
        self.tasks = tasks
    async def post(self):
        for task in self.tasks:
            print(f"task {task}. TargetPlatforms {task.targetPlatforms}")
            for platform in task.targetPlatforms:
                print(f"platform {platform}")
                match SupportedPlatforms(platform):
                    case SupportedPlatforms.X:
                        await self.x_poster.post(post=task.post)
                    case SupportedPlatforms.Telegram:
                        await self.telegram_poster.post(post=task.post)
                    case _:
                        print(f"Unsopported Platfrom{task.targetPlatforms}")
