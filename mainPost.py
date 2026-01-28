import asyncio

from Post import Post
from Poster import Poster
from PutawayTask import PutawayTask
from appTypes.SupportedPlatforms import SupportedPlatforms
from putaway.PutawayPostBase import PutawayPostBase


async def main():
    putawayPost : PutawayPostBase
    post = Post(caption="Hello World", media_paths=["./emoji.jpg", "C:\\Users\\MasterIlidan\\Downloads\\машинка.mp4"])
    task = PutawayTask(post =post, target_platforms=[SupportedPlatforms.Telegram, SupportedPlatforms.X])
    poster = Poster(tasks=[task])
    await poster.post()

if __name__ == '__main__':
    asyncio.run(main())