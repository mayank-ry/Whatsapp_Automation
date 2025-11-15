# Whatsapp_Automation
📱 WhatsApp Automatic Message Sender (Python + Selenium)

Automate WhatsApp messaging using Python and Selenium!
This tool reads contacts from an Excel file and sends customized messages (including multiline text) to each number automatically.

🚀 Features

✔ Send messages automatically to any number

✔ Reads contacts from an Excel file (.xlsx)

✔ Customized multiline messages supported

✔ WhatsApp Web automation using Selenium

✔ Auto-wait for QR Scan

✔ Skips invalid numbers

✔ Shows success/failure status for each contact

✔ Easy to modify message & delay settings

📂 Project Structure
Whatsapp_Automation/
│── whatsapp.py
│── requirement.txt
│── demo_contact.xlsx
│── chromedriver-win64/
│     └── chromedriver.exe
└── README.md

🛠 Requirements

Install required dependencies:

pip install -r requirement.txt

Requirements include:

Python 3.x

Selenium

Pandas

WebDriver Manager / ChromeDriver

⚙ How It Works

Script loads contact numbers from Excel (contact.xlsx / demo_contact.xlsx)

Launches Chrome using Selenium

Opens WhatsApp Web

Waits for the user to scan QR code

Sends the message to all contacts one by one

Shows ✔ or ❌ for each number

📄 Example Excel File Format
Number
918888888888
919999999999
911234567890

Column name should be Number

Numbers must be in international format (91XXXXXXXXXX for India)

🧪 Usage

Run the script:

python whatsapp.py


You will see:

QR Scan karo, then press ENTER:
Sending to 919876543210...
✔ Sent!
Sending to 919123456789...
❌ Could not find Send button

📝 Customize Message

Edit inside whatsapp.py:

message = """
Dear Students,
This is a sample multiline message.
Regards,
Your Institute
"""

🕒 Adjust Delay

Modify the sleep value in script:

time.sleep(3)  # seconds

⚠ Important Notes

WhatsApp Web UI changes may break the code — you may need to update XPaths.

Do not spam users — WhatsApp may temporarily block automated behavior.

Use responsibly for educational or official notifications.

🛡 License

This project uses the MIT License — free to use, modify, and distribute.

🤝 Contributing

Pull requests and improvements are welcome!

⭐ Show Support

If you like this project, give the repo a ⭐ star on GitHub!
