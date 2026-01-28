from io import IOBase

from appTypes.MediaType import MediaType

class Media:
    mediaType: MediaType
    media: IOBase
    mediaPath:str
    def __init__(self, media_type: MediaType, media_path: str):

        self.media = open(media_path, "rb")
        self.mediaType = media_type
        self.mediaPath = media_path
        self.mediaType = media_type
        self.mediaPath = media_path
