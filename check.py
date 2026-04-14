import asyncio
import re
from telethon import TelegramClient, events

api_id = 2040
api_hash = "b18441a1ff607e10a989891a5462e627"
phone = "+79939168259"

client = TelegramClient('session', api_id, api_hash)
processed_checks = set()

async def click_button_fast(duration=3.0, delay_before=0.01):
    import time
    # Ждём перед началом кликов
    await asyncio.sleep(delay_before)
    
    start = time.time()
    clicks = 0
    
    while time.time() - start < duration:
        try:
            async for msg in client.iter_messages('gminesbot', limit=1):
                if msg and msg.buttons:
                    for row in msg.buttons:
                        for btn in row:
                            if 'Получить' in btn.text or '$' in btn.text or '💰' in btn.text or '🛒' in btn.text:
                                await btn.click()
                                clicks += 1
                                await asyncio.sleep(0.005)
                elif msg and msg.text:
                    if 'получено' in msg.text.lower():
                        print(f"🎉 ПОЛУЧЕНО! Кликов: {clicks}")
                        return clicks
                    elif 'не доступен' in msg.text.lower() or 'истек' in msg.text.lower():
                        print(f"⏰ ПРОСРОЧЕН! Кликов: {clicks}")
                        return clicks
        except:
            pass
        await asyncio.sleep(0.005)
    
    return clicks

@client.on(events.NewMessage)
async def handler(event):
    text = event.message.text or ''
    if 'https://t.me/gminesbot?start=check_' in text:
        match = re.search(r'start=([a-zA-Z0-9_]+)', text)
        if match:
            code = match.group(1)
            if code in processed_checks:
                return
            processed_checks.add(code)
            
            print(f"\n🎯 ЧЕК: {code}")
            await client.send_message('gminesbot', f'/start {code}')
            print("📨 /start отправлен, жду 700 мс...")
            
            clicks = await click_button_fast(duration=3.0, delay_before=0.7)
            print(f"✅ Кликов: {clicks}")
            print("=" * 50)

async def main():
    await client.start(phone)
    print("=" * 50)
    print("🚀 БОТ ЗАПУЩЕН")
    print("📡 Ловлю чеки отовсюду")
    print("⚡ Задержка перед кликом: 700 мс")
    print("=" * 50)
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
