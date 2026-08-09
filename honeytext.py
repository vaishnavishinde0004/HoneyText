import os
import time
import requests

from dotenv import load_dotenv
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def send_telegram_alert(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": message
        }
    )


class HoneyTextHandler(FileSystemEventHandler):

    def on_modified(self, event):

        if not event.is_directory:

            print("[!] HoneyText was modified!")

            message = (
                "🚨 HoneyText Alert!\n\n"
                "Someone modified the honeypot file.\n\n"
                f"File: {event.src_path}"
            )

            send_telegram_alert(message)


observer = Observer()
handler = HoneyTextHandler()

observer.schedule(
    handler,
    path=".",
    recursive=False
)

observer.start()

print("[*] HoneyText is running...")
print("[*] Waiting for suspicious activity...")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    observer.stop()

observer.join()