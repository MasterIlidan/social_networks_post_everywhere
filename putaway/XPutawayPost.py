from typing import override

from Post import Post
from putaway.PutawayPostBase import PutawayPostBase


class XPutawayPost(PutawayPostBase):
    @override
    async def post(self, post: Post):
        print(f"post from x poster: "
              f"caption: {post.caption}\n" 
              f"media: {post.media}\n"
              f"hasImage: {post.hasImage}\n"
              f"hasAudio: {post.hasAudio}\n"
              f"hasVideo: {post.hasVideo}\n"
              f"hasDocument: {post.hasDocument}\n")


    @override
    def check(self, post: Post):
        print("check from x poster", post)