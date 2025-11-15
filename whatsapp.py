from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
import urllib.parse

# Read excel
df = pd.read_excel("Your Excel File")

group_link = "Your Group Link"

message = f"""
प्रिय विद्यार्थियों,
Unique Computer Institute द्वारा कराई जाने वाली परीक्षा से जुड़ी सभी महत्वपूर्ण जानकारी और अपडेट पाने के लिए कृपया हमारे WhatsApp ग्रुप से जुड़ें।
ग्रुप जॉइन करने के लिए नीचे दिए गए लिंक पर क्लिक करें:

👉 {group_link}
""" #your message

final_message = urllib.parse.quote(message)

driver = webdriver.Chrome()
driver.get("https://web.whatsapp.com") #whatsapp web link

input("QR Scan karo, then ENTER:") #scan qr to send msgs through that whatsapp account

for i, row in df.iterrows():
    number = str(row["Number"]).strip()

    try:
        print(f"Sending to {number}...")

        # open chat
        driver.get(f"https://web.whatsapp.com/send?phone={number}&text={final_message}") #message send link
        time.sleep(30)  # wait longer for chat delay time between mesgs

        # Try all possible XPaths for send button
        xpaths = [
            "//span[@data-icon='send']",
            "//button[@aria-label='Send message']",
            "//button[@aria-label='Send']",
            "//div[@role='button' and @aria-label='Send']"
        ]

        send_btn = None
        for xp in xpaths:
            try:
                send_btn = driver.find_element(By.XPATH, xp)
                break
            except:
                continue

        if send_btn:
            send_btn.click()
            print("✔ Sent!\n")
        else:
            print("❌ Could not find Send button\n")

        time.sleep(4)

    except Exception as e:
        print("Error:", e)
        time.sleep(4)
        continue

print("Done!")
