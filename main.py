from flask import Flask
from threading import Thread
from telethon import TelegramClient, functions, errors
import asyncio
import time

# --- إعدادات Flask لضمان استمرار العمل 24 ساعة ---
app = Flask('')

@app.route('/')
def home():
    return "الأداة تعمل بنجاح!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# تشغيل السيرفر الوهمي
keep_alive()

# --- إعدادات أداة التليجرام ---
api_id = 25951888
api_hash = '708dca0c86fc951551f29306d21ff933'
target_username = 'm_h_d'

client = TelegramClient('session_name', api_id, api_hash)

async def claim_username():
    print(f"جاري مراقبة اليوزر: @{target_username}")
    
    while True:
        try:
            # محاولة فحص اليوزر
            result = await client(functions.contacts.ResolveUsernameRequest(target_username))
            print(f"[{time.strftime('%H:%M:%S')}] اليوزر لا يزال مأخوذاً...")
        
        except errors.rpcerrorlist.UsernameNotOccupiedError:
            print(f"!!! اليوزر @{target_username} أصبح متاحاً الآن! جاري الحجز...")
            try:
                # محاولة تغيير يوزر حسابك الحالي إلى اليوزر المتاح
                await client(functions.account.UpdateUsernameRequest(target_username))
                print("تم حجز اليوزر بنجاح وتحويله لحسابك!")
                break
            except Exception as e:
                print(f"فشل الحجز: {e}")
                break
        
        except errors.FloodWaitError as e:
            print(f"يجب الانتظار لمدة {e.seconds} ثانية بسبب قيود تليجرام.")
            await asyncio.sleep(e.seconds)
        
        except Exception as e:
            print(f"خطأ غير متوقع: {e}")

        # وقت الانتظار (10 ثوانٍ) لتجنب الحظر
        await asyncio.sleep(10) 

async def main():
    await client.start()
    await claim_username()

# تشغيل الأداة
with client:
    client.loop.run_until_complete(main())
  
