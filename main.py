import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

def request(method, data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(API + method, data=body)
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.loads(response.read())

def answer(text):
    msg = text.lower()

    if any(x in msg for x in ["salom", "assalomu", "hello"]):
        return "Assalomu alaykum! Xabaringiz uchun rahmat. Sizga qanday yordam bera olaman?"

    if any(x in msg for x in ["narx", "qancha", "summa"]):
        return "Narxlar haqida ma'lumotni aniqlashtirib, sizga javob beramiz."

    if any(x in msg for x in ["rahmat", "raxmat"]):
        return "Arzimaydi! Yana savollaringiz bo‘lsa, yozishingiz mumkin."

    if any(x in msg for x in ["anime", "anizot"]):
        return "Anime haqida savolingizni yozing. Tez orada javob beramiz."

    if any(x in msg for x in ["kasting", "akademiya"]):
        return "Kasting va akademiya haqida ma'lumot olish uchun savolingizni yozib qoldiring."

    return "Xabaringizni qabul qildim. Tez orada sizga javob beramiz!"

offset = 0

while True:
    try:
        result = request("getUpdates", {
            "offset": offset,
            "timeout": 50,
            "allowed_updates": json.dumps(["business_message"])
        })

        for update in result.get("result", []):
            offset = update["update_id"] + 1
            msg = update.get("business_message")

            if not msg or not msg.get("text"):
                continue

            if msg.get("from", {}).get("is_bot"):
                continue

            connection = msg.get("business_connection_id")
            if not connection:
                continue

            request("sendMessage", {
                "business_connection_id": connection,
                "chat_id": msg["chat"]["id"],
                "text": answer(msg["text"])
            })

    except Exception as e:
        print("Xatolik:", e)
        time.sleep(5)
