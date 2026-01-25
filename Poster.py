from PutawayTask import PutawayTask as PutawayTask
from appTypes.SupportedPlatforms import SupportedPlatforms


class Poster:
    tasks: list[PutawayTask] = []
    def __init__(self, tasks: list[PutawayTask]):
        self.tasks = tasks
    def post(self):
        for task in self.tasks:
            print(f"task {task}. TargetPlatforms {task.targetPlatforms}")
            for platform in task.targetPlatforms:
                print(f"platform {platform}")
                match SupportedPlatforms:
                    case SupportedPlatforms.X:
                        print("Post to X")
                    case SupportedPlatforms.Telegram:
                        print("Post to Telegram")
                    case _:
                        print(task.targetPlatforms)
