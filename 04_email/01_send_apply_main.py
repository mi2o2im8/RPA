from account import *
import smtplib
from email.message import EmailMessage

applicants= [
    ("aix","손흥민","1234"),
    ("web","김민재","5678"),
    ("aix","류현진","1111"),
    ("aix","곽찬호","2222"),
    ("web","김연아","3333"),
    ("design","박세리","4444")
]

with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

    for course, name, phone in applicants:
        msg= EmailMessage()

        msg['Subject']= '모의 면접 신청합니다.'
        msg['From']= EMAIL_ADDRESS
        msg['To']= 'mi2o2im8@gmail.com'
        msg.set_content(f'{course}/{name}/{phone}')

        smtp.send_message(msg)

        print(f"{name} 신청 메일 전송 완료!")
print("모든 신청 메일 전송 완료!")