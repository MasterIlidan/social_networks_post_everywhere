import asyncio
import telegram


async def main():
    bot = telegram.Bot("8503698663:AAG7CNUVKIxRBEFURBRQt0ibLTKsThx3Knk")
    print("Updating...")
    async with bot:
        updates = (await bot.get_updates())
        for update in updates:
            print(update)

    print()
    print("Post message")
    async with bot:
        post = (await bot.send_photo(chat_id=-1003542014583,
                                     photo=open('./emoji.jpg', 'rb'),
                                     caption="<b>This</b> is <i>formatted caption</i> to pic with thumb up",
                                     parse_mode="HTML"))
        print(post)
    #async with bot:
        #await bot.send_message(text='Hi MasterIllidan!', chat_id=870400157)
        #print(await bot.get_me())


if __name__ == '__main__':
    asyncio.run(main())