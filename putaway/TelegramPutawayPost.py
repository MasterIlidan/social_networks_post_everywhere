from putaway.PutawayPostBase import PutawayPostBase


class TelegramPutawayPost(PutawayPostBase):
    def check(post):
        print("hello from telegram poster", post)