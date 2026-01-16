from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import requests

app = FastAPI()

TOKEN = "8388541347:AAELgCyr3TzDkmv21c2Mve-ouzPT7V8Llr0"
CHAT_ID = "1254404036"

HTML_FORM = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Форма обратной связи</title>
</head>
<body>
<h2>Форма обратной связи</h2>
<form action="/send" method="post">
    <input type="text" name="name" placeholder="Ваше имя" required><br><br>
    <input type="email" name="email" placeholder="Email" required><br><br>
    <textarea name="message" placeholder="Сообщение" required></textarea><br><br>
    <button type="submit">Отправить</button>
</form>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def form():
    return HTML_FORM

@app.post("/send")
async def send(name: str = Form(...),
              email: str = Form(...),
              message: str = Form(...)):
    text = f"Новое сообщение с формы:\\nИмя: {name}\\nEmail: {email}\\nСообщение:\\n{message}"
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.get(url, params={"chat_id": CHAT_ID, "text": text})
    return {"status": "ok"}