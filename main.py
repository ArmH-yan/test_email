import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


# email = "arman.har2007@gmail.com"
# reciever_email = "armhyan.contact@gmail.com"

# subject = input("Subject: ")
# body = ""

# text = f"Subject {subject}\n\n{body}"

# server = smtplib.SMTP("smtp.gmail.com", 587)
# server.starttls()

# server.login(email, "")

# server.sendmail(email, reciever_email, text)


# 1. Setup email configuration
SMTP_SERVER = "smtp.gmail.com"  # Change to your provider's SMTP server
SMTP_PORT = 587
SENDER_EMAIL = "arman.har2007@gmail.com"
SENDER_PASSWORD = "chmxcxrbqsotiewp"  # Use an App Password, not your regular password
RECEIVER_EMAIL = "armhyan.contact@gmail.com"

# 2. Create the email message container
message = MIMEMultipart("alternative")
message["Subject"] = "The Safety is №1 Priority"
message["From"] = SENDER_EMAIL
message["To"] = RECEIVER_EMAIL

# 3. Write the HTML content (The customized design)

with open("email.html", "r", encoding="utf-8") as file:
    html_content = file.read()

# 4. Attach the HTML to the email
part_html = MIMEText(html_content, "html")
message.attach(part_html)

# 5. Connect to server and send
try:
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()  # Upgrade connection to secure
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message.as_string())
    print("Beautiful HTML email sent successfully!")
except Exception as e:
    print(f"Error: {e}")
