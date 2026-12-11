from rubpy import Client
from datetime import datetime
import asyncio

client = Client("session") # نام سشن شما

async def update_bio():
    while True:
        now = datetime.now()
        newbio = f"𝑰 𝒔𝒎𝒊𝒍𝒆 𝒔𝒐 𝒏𝒐 𝒐𝒏𝒆 𝒂𝒔𝒌𝒔 𝒘𝒉𝒚 𝒎𝒚 𝒆𝒚𝒆𝒔 𝒂𝒓𝒆 𝒘𝒆𝒕 . . .\n\n{now.strftime('%H:%M')}"
        try:
            await client.update_profile(bio=newbio)
            print(f"بیوگرافی آپدیت شد: {newbio}")
        except Exception as e:
            print(f"خطا: {e}")
        await asyncio.sleep(60)

async def main():
    await client.start()
    try:
        await update_bio()
    finally:
        await client.stop()

asyncio.run(main())
