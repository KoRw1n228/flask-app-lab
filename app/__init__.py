from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import config_modes

# Ініціалізація розширень
db = SQLAlchemy()
migrate = Migrate()

def create_app(config_name='default'):
    app = Flask(__name__)

    # Завантаження конфігурації
    # Використовуємо config_modes, як ми виправили раніше
    app.config.from_object(config_modes[config_name])

    # Ініціалізація розширень з додатком
    db.init_app(app)
    migrate.init_app(app, db)

    # ---------------------------------------
    # Реєстрація Blueprints
    # ---------------------------------------

    # 1. Користувачі
    from app.users import users_bp
    app.register_blueprint(users_bp, url_prefix='/users')

    # 2. Пости (Блог)
    from app.posts import posts_bp
    app.register_blueprint(posts_bp, url_prefix='/post')

    # 3. Головні сторінки (Main)
    # Ми беремо main_bp з app/views.py
    from app.views import main_bp
    app.register_blueprint(main_bp)

    # ---------------------------------------
    # Обробка помилок
    # ---------------------------------------
    @app.errorhandler(404)
    def not_found(e):
        return render_template('404.html'), 404

    return app