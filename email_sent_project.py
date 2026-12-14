import smtplib
from email.message import EmailMessage


sender = 'gundlapellinikhiln@gmail.com'
password = 'cytsxxwyazuow'
receiver = 'gundlapellinikhil07@gmail.com'
message = "hi nikhl how are you ?"
with smtplib.SMTP('smtp.gmail.com', 587) as conn:
    conn.starttls()
    conn.login(sender, password)
    conn.sendmail(sender, receiver, message)
print('message sent successfully')


sender = 'gundlapellinikhiln@gmail.com'
password = 'cytsxxwyazuow'
receiver = ['gundlapellinikhil07@gmail.com', 'gundlapellinikhil07@gmail.com']
msgobj  = EmailMessage()
msgobj ['From'] = 'gundlapellinikhiln@gmail.com'
msgobj ['Bcc'] = ',' .join('receivers')
msgobj ['subject'] = 'SMTP MAIL'
msgobj.set_content('hi nikhil where are you')
filenames = ['day04.py' , 'day05.py']
for filename in filenames:
    with open (filename, 'rb') as file:
        data = file.read()
        msgobj.add_attachment(data, maintype = 'application', subtype = 'octet-stream', filename=filename)
    with smtplib.SMTP('smtp.gmail.com', 587) as conn:
        conn.starttls()
        conn.login(sender,password)
        conn.send_message(msgobj)
    print('message sent succuessfully')
