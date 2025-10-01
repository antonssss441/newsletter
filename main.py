from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import os
from dotenv import load_dotenv


def main():
    load_dotenv()
    msg = MIMEMultipart()
    msg["From"] = "qazwsx12346789@yandex.ru"
    msg["To"] = "qazwsx12346789@yandex.ru"
    msg["Subject"] = "Важное сообщение"
    completed_modules = ["Командная строка", "Введение в Python", "Введение в JS", "WEB-разработка"]
    uncompleted_modules = ["Основы Python", "Github", "API"]
    time = "1 год"
    text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {completed_modules}! Сейчас я работаю над модулями {uncompleted_modules}. Обучение мне нравится, я получил море знаний!"
    if not completed_modules:
        text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {uncompleted_modules}. Пока что я улучшаю свои навыки и узнаю много нового!"
    msg.attach(MIMEText(text, "plain"))
    server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
    email = "qazwsx12346789@yandex.ru"
    password = os.getenv("PASSWORD")
    server.login(email, password)
    server.sendmail(msg["From"], msg["To"], msg.as_string())
    server.quit()


if __name__ == '__main__':
    main()