from flask import Flask

# Створюємо екземпляр нашого додатку
app = Flask(__name__)

# Цей рядок завантажить конфігурацію з файлу config.py [cite: 33]
# Ми створимо цей файл на наступному кроці
app.config.from_pyfile('../config.py')

# Імпортуємо наші маршрути (views)
# Цей імпорт має бути *після* створення 'app'
from app import views