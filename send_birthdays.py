import csv
from datetime import date
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

CSV_FILE = "members.csv"

# configure sender email
SENDER_EMAIL = "isrealolalere09@gmail.com"
APP_PASSWORD = "jipd lltd fpsh yjdc"

today = date.today()
today_str = today.strftime("%m-%d")  # compare month and day

with open(CSV_FILE, newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        bday = row["dob"]
        bday_month_day = "-".join(bday.split("-")[1:])

        if bday_month_day == today_str:

            receiver_email = row["email"]
            full_name = row["first_name"] + " " + row["last_name"]

            msg = MIMEMultipart()
            msg["From"] = SENDER_EMAIL
            msg["To"] = receiver_email
            msg["Subject"] = "Happy Birthday 🎉"

            body = f"""
Dear {full_name},

The CMDA family celebrates you today.
May your year be filled with joy and purpose.

Happy Birthday!
"""
            msg.attach(MIMEText(body, "plain"))

            try:
                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(SENDER_EMAIL, APP_PASSWORD)
                server.sendmail(SENDER_EMAIL, receiver_email, msg.as_string())
                server.quit()
                print(f"Sent to {full_name}")
            except Exception as e:
                print("Failed:", e)
