# Счётчик обновлений страницы

Веб-приложение на Python, которое показывает,
сколько раз обновили страницу.

## Запуск в Docker
Нужен только Docker. Из папки src/python:
docker build -t metrics_app:1.1.1 .
docker run —rm -p 7000:7000 metrics_app:1.1.1

Откройте http://localhost:7000

## Запуск без Docker
Нужен Python 3.12.3:
pip install -r requirements.txt
python app.py
