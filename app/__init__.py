import logging
from flask import Flask
 
logging.basicConfig(
    filename='app.log', 
    level=logging.INFO, 
    format='%(asctime)s %(levelname)s: %(message)s'
)

app = Flask(__name__)
from flask import Flask

# 1. СТВОРЕННЯ APP (РЯДОК 3)
app = Flask(__name__)

# 2. ЗАВАНТАЖЕННЯ КОНФІГУРАЦІЇ (РЯДОК 6)
# ЦЕЙ РЯДОК МАЄ БУТИ ТУТ, ПЕРЕД УСІМА ІНШИМИ ІМПОРТАМИ
app.config.from_pyfile('../config.py')

# 3. РЕЄСТРАЦІЯ МАРШРУТІВ ТА BLUEPRINT-ІВ (ПІСЛЯ КОНФІГУРАЦІЇ)
# Маршрути з lab2 (/, /contacts)
from app import views 

# --- Реєстрація 'users' ---
from app.users import users_bp
app.register_blueprint(users_bp, url_prefix='/users') 

# --- Реєстрація 'products' ---
from app.products import products_bp
app.register_blueprint(products_bp, url_prefix='/products')