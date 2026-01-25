from PutawayPost import PutawayPostBase


class XPutawayPost(PutawayPostBase):
    def check(self, post):
        print("hello from x poster", post)