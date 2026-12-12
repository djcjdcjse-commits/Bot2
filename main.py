import asyncio
import random
import threading
import os
from flask import Flask
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ.get("API_ID", 0))
API_HASH = os.environ.get("API_HASH", "")
SESSION_STRING = os.environ.get("SESSION_STRING", "")
BOT_USERNAME = '@PlayQuestHelperBot'

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot 2 is running 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

async def click_button(bot, text_part):
    messages = await client.get_messages(bot, limit=5)
    for msg in messages:
        if msg.buttons:
            for row in msg.buttons:
                for button in row:
                    if text_part in button.text:
                        await button.click()
                        print(f"✅ تم الضغط على: {button.text}")
                        return True
    print(f"⚠️ لم أجد الزر: {text_part}")
    return False

async def main():
    await client.start()
    print("✅ البوت الثاني اشتغل بنجاح!")
    
    numbers_pool = list(range(290, 301))
    random.shuffle(numbers_pool)

    while True:
        try:
            if not numbers_pool:
                numbers_pool = list(range(290, 301))
                random.shuffle(numbers_pool)
            
            chosen_number = numbers_pool.pop()

            # 1. الضغط على "إرسال مرة أخرى"
            await click_button(BOT_USERNAME, "إرسال مرة أخرى")
            await asyncio.sleep(4)

            # 2. الضغط على "إدخال يدوي"
            await click_button(BOT_USERNAME, "إدخال يدوي")
            await asyncio.sleep(4)

            # 3. إرسال الرقم المختار (290 - 300)
            await client.send_message(BOT_USERNAME, str(chosen_number))
            print(f"🚀 تم إرسال الرقم: {chosen_number}")

            # الانتظار 3 دقائق و 5 ثواني
            await asyncio.sleep(185)

        except Exception as e:
            print(f"⚠️ صار خطأ بسيط: {e}، رح أرجع أحاول بعد دقيقة")
            await asyncio.sleep(60)

if __name__ == '__main__':
    threading.Thread(target=run_web, daemon=True).start()
    with client:
        client.loop.run_until_complete(main())
