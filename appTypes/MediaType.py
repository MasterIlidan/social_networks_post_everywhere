from enum import Enum


def get_media_type(media_path) -> MediaType:
    if media_path.endswith(".mp4") | media_path.endswith(".mkv") | media_path.endswith(".webm"):
        return MediaType.Video
    if media_path.endswith(".jpg") | media_path.endswith(".jpeg") | media_path.endswith(".png"):
        return MediaType.Image
    if media_path.endswith(".mp3") | media_path.endswith(".ogg") | media_path.endswith(".wav"):
        return MediaType.Audio
    return MediaType.Document


class MediaType(Enum):
    Image = "Image"
    Video = "Video"
    Audio = "Audio"
    Document = "Document"