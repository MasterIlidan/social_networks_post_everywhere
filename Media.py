from fileinput import FileInput

from appTypes.MediaType import MediaType

mediaType: MediaType
media: FileInput
class Media:
    def __init__(self, media_type: MediaType, media_path: str):
        self.media = open(media_path)
        self.mediaType = media_type
