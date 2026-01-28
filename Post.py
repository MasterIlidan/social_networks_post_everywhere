from collections.abc import Sequence

from Media import Media
from appTypes import MediaType
from appTypes.CaprionFormatType import CaptionFormatType

class Post:
    caption: str
    captionFormat: CaptionFormatType
    media: Sequence[Media]
    hasMedia: bool
    hasVideo: bool
    hasAudio: bool
    hasImage: bool
    hasDocument: bool
    def __init__(self, caption: str, caption_format: CaptionFormatType, media_paths: list[str]):
        self.hasMedia = not media_paths
        self.hasVideo = False
        self.hasAudio = False
        self.hasImage = False
        self.hasDocument = False
        self.caption = caption
        #TODO: разобраться с форматированием
        self.captionFormat = caption_format
        self.media = []
        for mediaPath in media_paths:
            media_type = MediaType.get_media_type(mediaPath)
            match media_type:
                case MediaType.MediaType.Image:
                    self.hasImage = True
                case MediaType.MediaType.Video:
                    self.hasVideo = True
                case MediaType.MediaType.Audio:
                    self.hasAudio = True
                case MediaType.MediaType.Document:
                    self.hasDocument = True
            self.media.append(Media(media_type= media_type, media_path= mediaPath))
