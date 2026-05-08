import smtplib
import os

from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def email_sender(final_result):
    EMAIL_USER=os.getenv("EMAIL_USER")
    EMAIL_PASS=os.getenv("EMAIL_PASS")

    msg=MIMEText(str(final_result))

    msg["Subject"]="Daily Nepse Report"
    msg["From"]=EMAIL_USER
    msg["To"]="bsaujanya2005@gmail.com"

    with smtplib.SMTP("smtp.gmail.com", 587) as server:

        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)

        server.send_message(msg)

    return "email sent successfully"


