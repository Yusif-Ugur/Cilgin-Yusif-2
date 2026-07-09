from playwright.sync_api import sync_playwright
from datetime import datetime
import time
import requests
import os

TOKEN = os.getenv("8759212084:AAFhdRYmKQODj9RXr6khXjZOuKpBW5u88u8")
CHAT_ID = os.getenv("1024924478")

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def check_ticket():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://ticket.ady.az/en/ticket-search-en/")
        page.wait_for_timeout(5000)

        page.locator("input").nth(0).fill("Tbilisi")
        page.locator("input").nth(1).fill("Baku")

        today = datetime.now().strftime("%Y-%m-%d")
        page.locator("input").nth(2).fill(today)

        page.locator("button").click()
        page.wait_for_timeout(7000)

        content = page.content()
        browser.close()

        if "No seats available" in content:
            return False
        else:
            return True

while True:
    try:
        if check_ticket():
            send_telegram("🔥 Bilet tapıldı!\nhttps://ticket.ady.az/")
            break
    except:
        pass

    time.sleep(60)