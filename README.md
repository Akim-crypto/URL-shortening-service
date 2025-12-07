URL Shortener API (FastAPI + JSON)

Небольшой сервис для сокращения URL на FastAPI.
Данные хранятся в простом data.json файле без базы данных.

Возможности
Создать новый короткий URL: POST /shorten
Получить оригинальный URL по коду: GET /shorten/{short_code}
Обновить существующий URL: PUT /shorten/{short_code}
Удалить URL: DELETE /shorten/{short_code}
Получить статистику (количество обращений): GET /shorten/{short_code}/stats

Установка и запуск

# Установка зависимостей
pip install -r requirements.txt

# Запуск приложения
uvicorn app.main:app --reload --port 8000
После запуска:

Документация: http://localhost:8000/docs (Swagger UI)​

Корневой эндпоинт: GET / → { "message": "URL Shortener API is running" }

Файл data.json создаётся автоматически при первом успешном запросе POST /shorten.



------------------------------------------
Примеры запросов
Создать короткий URL
POST /shorten
Content-Type: application/json

{
  "url": "https://www.example.com/very/long/path/to/test"
}
Ответ 201 Created:

json
{
  "id": 1,
  "url": "https://www.example.com/very/long/path/to/test",
  "shortCode": "AbC1234",
  "createdAt": "2025-12-07T15:00:00Z",
  "updatedAt": "2025-12-07T15:00:00Z"
}
Получить URL
GET /shorten/AbC1234

Статистика
GET /shorten/AbC1234/stats

Обновить URL
PUT /shorten/AbC1234
Content-Type: application/json

{
  "url": "https://httpbin.org/get"
}

Удалить URL
DELETE /shorten/AbC1234