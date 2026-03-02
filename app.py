from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

import models

app = FastAPI()

# -----------------------------------------------------------
# Задание 1.1 – JSON‑приветствие (доступно по /hello)
# -----------------------------------------------------------
@app.get("/hello")
async def hello():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# -----------------------------------------------------------
# Задание 1.2 – HTML‑страница на корневом маршруте
# -----------------------------------------------------------
@app.get("/")
async def read_root():
    return FileResponse("index.html")

# -----------------------------------------------------------
# Задание 1.3 – POST /calculate с двумя числами
# -----------------------------------------------------------
class CalculateRequest(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
async def calculate(data: CalculateRequest):
    result = data.num1 + data.num2
    return {"result": result}

# -----------------------------------------------------------
# Задание 1.4 – GET /users (возвращает заранее созданного пользователя)
# -----------------------------------------------------------
# Создаём экземпляр модели User (укажите свои имя и фамилию)
user_instance = models.User(name="Иван Петров", id=1)

@app.get("/users")
async def get_user():
    return user_instance

# -----------------------------------------------------------
# Задание 1.5 – POST /user (проверка совершеннолетия)
# -----------------------------------------------------------
@app.post("/user")
async def check_adult(user: models.UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# -----------------------------------------------------------
# Задания 2.1 и 2.2 – POST /feedback (сохраняет отзыв с валидацией)
# -----------------------------------------------------------
feedbacks = []  # хранилище отзывов

@app.post("/feedback")
async def submit_feedback(feedback: models.Feedback):
    # Валидация уже выполнена Pydantic (включая проверку запрещённых слов)
    feedbacks.append(feedback.model_dump())  # сохраняем отзыв
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

# (необязательно) эндпоинт для просмотра всех отзывов
@app.get("/feedbacks")
async def get_feedbacks():
    return feedbacks