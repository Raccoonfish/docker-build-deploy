from itertools import count
from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

page_refresh_counter = Counter('page_refresh_count', 'Количество обновлений страницы')
views = count(1)

@app.route('/')
def index():
    page_refresh_counter.inc()
    return f"Количество обновлений страницы: {next(views)}"

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7000)