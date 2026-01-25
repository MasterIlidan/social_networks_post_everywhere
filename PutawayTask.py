from appTypes.SupportedPlatforms import SupportedPlatforms
from Post import Post

class PutawayTask:
    post: Post
    targetPlatforms : list[SupportedPlatforms]

    def __init__(self, post: Post, target_platforms: list[SupportedPlatforms]):
        self.post = post
        self.targetPlatforms = target_platforms