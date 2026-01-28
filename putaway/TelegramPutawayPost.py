from typing import override, Sequence, Union

import telegram
from telegram import InputMediaPhoto, InputMediaVideo, InputMediaDocument, InputMediaAudio, InputFile

from Post import Post
from appTypes.MediaType import MediaType
from putaway.PutawayPostBase import PutawayPostBase

def get_telegram_bot_token() -> str:
    file = open("TelegramToken.txt", "r")
    token = file.read()
    file.close()
    return token

bot = telegram.Bot(get_telegram_bot_token())
chat_id = -1003542014583

class TelegramPutawayPost(PutawayPostBase):
    @override
    def check(self, *post: Post):
        print("check from telegram poster", post)
    @override
    async def post(self, post:Post):
        print(f"post from telegram poster: "
              f"caption: {post.caption}\n" 
              f"media: {post.media}\n"
              f"media count: {len(post.media)}\n"
              f"hasImage: {post.hasImage}\n"
              f"hasAudio: {post.hasAudio}\n"
              f"hasVideo: {post.hasVideo}\n"
              f"hasDocument: {post.hasDocument}\n")
        if post.hasMedia:
            print("post telegram without media")
            async with bot:
                post = (await bot.send_message(chat_id=chat_id,
                                           text=post.caption,
                                           # parse_mode=post.captionFormat.value
                                               ))
            return
        else:
            print("post telegram with media")
            media_sequence : list[Union[InputMediaAudio|InputMediaVideo|InputMediaDocument|InputMediaPhoto]] = []
            for media in post.media:
                match media.mediaType:
                    case MediaType.Image:
                        media_sequence.append(InputMediaPhoto(media=media.media,
                                                              filename=media.mediaPath.split('/')[-1]))
                    case MediaType.Video:
                        media_sequence.append(InputMediaVideo(media=media.media,
                                                              filename=media.mediaPath.split('/')[-1]))
                    case MediaType.Audio:
                        media_sequence.append(InputMediaAudio(media=media.media,
                                                              filename=media.mediaPath.split('/')[-1]))
                    case MediaType.Document:
                        media_sequence.append(InputMediaDocument(media=media.media,
                                                              filename=media.mediaPath.split('/')[-1]))

            async with bot:
                post = await bot.send_media_group(chat_id=chat_id,
                                 caption=post.caption,
                                 # parse_mode=post.captionFormat.value,
                                 media=media_sequence)




