
import json
import time
import datetime
import requests

# Завантаження конфігурації
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

BOT_TOKEN = config["bot_token"]
CHAT_IDS = config["chat_ids"]

# Завантаження розкладу повідомлень
with open("messages_schedule.json", "r", encoding="utf-8") as f:
    SCHEDULE = json.load(f)

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "Markdown"
    }
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"Помилка надсилання в чат {chat_id}: {e}")

def main_loop():
    print("Бот запущено. Очікування...")
    sent_today = set()

    while True:
        now = datetime.datetime.now()
        current_time = now.strftime("%H:%M")

        # Очищення щодня о 00:01
        if current_time == "00:01":
            sent_today.clear()

        if current_time in SCHEDULE and current_time not in sent_today:
            message = SCHEDULE[current_time]
            for chat_id in CHAT_IDS:
                send_message(chat_id, message)
            sent_today.add(current_time)

        time.sleep(20)

if __name__ == "__main__":
    main_loop()
