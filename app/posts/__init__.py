from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

# 1. Створення екземплярів розширень (глобально, але без прив'язки до додатка)
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login' # Вказуємо сторінку логіну (опціонально)

def create_app():
    app = Flask(__name__)
    
    # Конфігурація
    app.config['SECRET_KEY'] = 'secret'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # 2. Прив'язка розширень до конкретного екземпляра додатка
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # 3. Імпорт та реєстрація Blueprints
    # Робимо імпорт всередині функції, щоб уникнути Circular Import
    from app.movies_bp.views import movies_bp
    app.register_blueprint(movies_bp)

    # Якщо у вас є окремий blueprint для авторизації (auth), додайте його тут:
    # from app.auth.views import auth_bp
    # app.register_blueprint(auth_bp)

    return app