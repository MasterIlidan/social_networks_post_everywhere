from typing import override

from Post import Post
from putaway.PutawayPostBase import PutawayPostBase


class XPutawayPost(PutawayPostBase):
    @override()
    def post(self, post: Post):
        print("post from x poster", post)

    @override
    def check(self, post: Post):
        print("check from x poster", post)