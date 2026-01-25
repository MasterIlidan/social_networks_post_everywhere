import Media
from appTypes import MediaType


class Post:
    caption: str
    media: list[Media.Media]
    def __init__(self, caption: str, media_paths: list[str]):
        self.caption = caption
        self.media = []
        for mediaPath in media_paths:
            self.media.append(Media.Media(media_type= MediaType.MediaType.Image, media_path= mediaPath))