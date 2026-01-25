from Post import Post
from Poster import Poster
from PutawayTask import PutawayTask
from appTypes.SupportedPlatforms import SupportedPlatforms
from putaway.PutawayPostBase import PutawayPostBase


def main():
    putawayPost : PutawayPostBase
    post = Post(caption="Hello World", media_paths=["./emoji.jpg"])
    print(post.media.pop(0).media)
    print(post.caption)
    task = PutawayTask(post = Post(caption="Hello World", media_paths=["./emoji.jpg"]), target_platforms=[SupportedPlatforms.Telegram, SupportedPlatforms.X])
    poster = Poster(tasks=[task])
    poster.post()

main()