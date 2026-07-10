from account import *
import smtplib
from email.message import EmailMessage
from imap_tools import MailBox

applicants= []

def send_result_mail(name, result, number):
    msg= EmailMessage()

    msg["From"]= EMAIL_ADDRESS
    msg["To"]= EMAIL_ADDRESS

    if result == "selected":
        msg["Subject"] = "[선정]모의 면접 신청"
        msg.set_content(f"{name}님 축하드립니다. 모의면접 대상자로 선정되셨습니다. (선정순번 {number}번)")
    else:
        msg["Subject"]= "[탈락] 모의 면접 신청"
        msg.set_content(
            f"{name}님 모의 면접 대상자에 아쉽게도 선정되지 못했습니다.\n"
            f"취소 인원이 발생하는 경우 연락드리겠습니다. (대기순번 {number}번)"
        )

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        smtp.send_message(msg)

with MailBox("imap.gmail.com").login(EMAIL_ADDRESS, EMAIL_PASSWORD, "INBOX") as mailbox:
    for mail in mailbox.fetch(reverse=False):
        if mail.subject == "모의 면접 신청합니다.":
            course, name, phone = mail.text.strip().split("/")
            applicants.append((course, name, phone))

for i, (course, name, phone) in enumerate(applicants):
    if i < 3:
        send_result_mail(name, "selected", i + 1)
        print(f"{name} 선정")
    
    else:
        send_result_mail(name, "failed", i - 2)
        print(f"{name} 대기")