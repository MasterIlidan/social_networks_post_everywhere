from typing import override

from Post import Post
from putaway.PutawayPostBase import PutawayPostBase


class TelegramPutawayPost(PutawayPostBase):
    @override
    def check(self, *post: Post):
        print("check from telegram poster", post)
    @override
    def post(self, *post:Post):
        print("post from telegram poster", post)